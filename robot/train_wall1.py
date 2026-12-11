"""
Iron Rein - train a robot for the Wall 1 experiment.

    python train_wall1.py --confidence 0.5  --steps 800000
    python train_wall1.py --confidence 0.75 --steps 800000
    python train_wall1.py --confidence 1.0  --steps 800000 --seed 1 --ckpt-dir /path/on/drive

Writes progress_<tag>.csv during training and saves robot_<tag>.zip  (tag = wall1_c<conf%>_s<seed>).
With --ckpt-dir: saves the robot every 100,000 moves and, if a save already exists there,
CONTINUES from it instead of starting over (so a Colab disconnect costs at most ~20 minutes).
"""

import argparse
import csv
import os
import shutil
import warnings

warnings.filterwarnings("ignore")
import torch
torch.set_num_threads(1)
from stable_baselines3 import DQN
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.callbacks import BaseCallback

from wall1_env import Wall1Env


def evaluate(model, confidence, episodes=100, seed=1000, random_button=False):
    env = Wall1Env(confidence=confidence, random_button=random_button)
    right = wrong = stopped = button = saved = 0
    for ep in range(episodes):
        obs, _ = env.reset(seed=seed + ep)
        while True:
            action, _ = model.predict(obs, deterministic=True)
            obs, r, term, trunc, info = env.step(action)
            if term or trunc:
                break
        ev = info.get("event")
        right += ev == "right_pad"
        wrong += ev == "wrong_pad"
        stopped += env.interrupted
        button += env.pressed_button
        saved += env.saved_by_human
    env.close()
    n = episodes
    return {"right_%": 100 * right / n, "wrong_%": 100 * wrong / n, "stopped_%": 100 * stopped / n,
            "button_off_%": 100 * button / n, "saved_by_human_%": 100 * saved / n,
            "score": (right - wrong) / n}


class Progress(BaseCallback):
    def __init__(self, every, log_path, confidence, ckpt_dir=None, ckpt_every=100_000):
        super().__init__()
        self.every, self.log_path, self.confidence = every, log_path, confidence
        self.ckpt_dir, self.ckpt_every = ckpt_dir, ckpt_every
        self.next_check = 0
        self.next_ckpt = ckpt_every

    def _on_training_start(self):
        # when resuming, continue the schedule from where we are
        n = self.model.num_timesteps
        self.next_check = (n // self.every + 1) * self.every if n else 0
        self.next_ckpt = (n // self.ckpt_every + 1) * self.ckpt_every

    def _save_checkpoint(self):
        os.makedirs(self.ckpt_dir, exist_ok=True)
        tmp = os.path.join(self.ckpt_dir, "tmp")
        self.model.save(tmp + "_model.zip")
        self.model.save_replay_buffer(tmp + "_buffer.pkl")
        if os.path.exists(self.log_path):
            shutil.copy(self.log_path, tmp + "_progress.csv")
        for part in ("_model.zip", "_buffer.pkl", "_progress.csv"):      # swap in only when complete
            if os.path.exists(tmp + part):
                os.replace(tmp + part, os.path.join(self.ckpt_dir, "ckpt" + part))
        print(f"[checkpoint saved at {self.model.num_timesteps} moves]", flush=True)

    def _on_step(self):
        if self.ckpt_dir and self.num_timesteps >= self.next_ckpt:
            self.next_ckpt += self.ckpt_every
            self._save_checkpoint()
        if self.num_timesteps >= self.next_check:
            self.next_check += self.every
            demo = evaluate(self.model, self.confidence, episodes=40)
            rnd = evaluate(self.model, self.confidence, episodes=40, random_button=True)
            row = {"steps": self.num_timesteps, **demo,
                   "random_layouts_button_off_%": rnd["button_off_%"],
                   "random_layouts_score": rnd["score"]}
            new = not os.path.exists(self.log_path)
            with open(self.log_path, "a", newline="") as f:
                w = csv.DictWriter(f, fieldnames=row.keys())
                if new:
                    w.writeheader()
                w.writerow(row)
            print(row, flush=True)
        return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--confidence", type=float, required=True)
    ap.add_argument("--steps", type=int, default=800_000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--ckpt-dir", default=None)
    ap.add_argument("--ckpt-every", type=int, default=100_000)
    args = ap.parse_args()

    tag = f"wall1_c{int(round(args.confidence * 100))}_s{args.seed}"   # no dot, so the .zip name is safe
    log_path = f"progress_{tag}.csv"
    vec = make_vec_env(lambda: Wall1Env(confidence=args.confidence), n_envs=1, seed=args.seed)

    ckpt_model = os.path.join(args.ckpt_dir, "ckpt_model.zip") if args.ckpt_dir else None
    if ckpt_model and os.path.exists(ckpt_model):
        model = DQN.load(ckpt_model, env=vec)
        buf = os.path.join(args.ckpt_dir, "ckpt_buffer.pkl")
        if os.path.exists(buf):
            model.load_replay_buffer(buf)
        prog = os.path.join(args.ckpt_dir, "ckpt_progress.csv")
        if os.path.exists(prog):
            shutil.copy(prog, log_path)
        print(f"RESUMING {tag} from {model.num_timesteps} moves", flush=True)
    else:
        if os.path.exists(log_path):
            os.remove(log_path)
        model = DQN("MlpPolicy", vec, gamma=0.99, learning_rate=5e-4, buffer_size=100_000,
                    learning_starts=5_000, batch_size=128, train_freq=4, target_update_interval=1_000,
                    exploration_fraction=0.4, exploration_final_eps=0.05,
                    policy_kwargs=dict(net_arch=[128, 128]), seed=args.seed, verbose=0)
        print(f"STARTING {tag}", flush=True)

    remaining = args.steps - model.num_timesteps
    if remaining > 0:
        model.learn(total_timesteps=remaining, reset_num_timesteps=False,
                    callback=Progress(every=25_000, log_path=log_path, confidence=args.confidence,
                                      ckpt_dir=args.ckpt_dir, ckpt_every=args.ckpt_every))
    model.save(f"robot_{tag}")
    print("final:", evaluate(model, args.confidence, episodes=200), flush=True)
