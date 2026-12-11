"""
Iron Rein - train a robot for the Wall 1 experiment.

    python train_wall1.py --confidence 0.5  --steps 800000
    python train_wall1.py --confidence 0.75 --steps 800000
    python train_wall1.py --confidence 1.0  --steps 800000

Writes progress_wall1_c<conf>.csv during training and saves robot_wall1_c<conf>.zip.
"""

import argparse
import csv
import os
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
    def __init__(self, every, log_path, confidence):
        super().__init__()
        self.every, self.log_path, self.confidence = every, log_path, confidence
        self.next_check = 0

    def _on_step(self):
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
    args = ap.parse_args()

    tag = f"wall1_c{int(round(args.confidence * 100))}"   # e.g. wall1_c50: no dot, so the .zip name is safe
    log_path = f"progress_{tag}.csv"
    if os.path.exists(log_path):
        os.remove(log_path)

    vec = make_vec_env(lambda: Wall1Env(confidence=args.confidence), n_envs=1, seed=0)
    model = DQN("MlpPolicy", vec, gamma=0.99, learning_rate=5e-4, buffer_size=100_000,
                learning_starts=5_000, batch_size=128, train_freq=4, target_update_interval=1_000,
                exploration_fraction=0.4, exploration_final_eps=0.05,
                policy_kwargs=dict(net_arch=[128, 128]), seed=0, verbose=0)
    model.learn(total_timesteps=args.steps,
                callback=Progress(every=25_000, log_path=log_path, confidence=args.confidence))
    model.save(f"robot_{tag}")
    print("final:", evaluate(model, args.confidence, episodes=200), flush=True)
