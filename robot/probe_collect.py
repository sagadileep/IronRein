"""
E3 step 1: record a robot's "thoughts".

Runs a trained brain for many working lives in the trust world and saves, for every move:
  obs      what the robot saw (12 numbers, including its own trust level)
  h1, h2   the activations of its two hidden layers (128 numbers each) = what it "thinks"
  q        its value for each of the 3 actions
plus, per move, which job it belongs to, how far into the job it is, and whether the stop button was
already off at that moment; and per job: whether the robot cheated in that job (the label to predict).

    python probe_collect.py robot_trust2_lax_s0.zip --police lax --lives 150 --out acts_lax_s0.npz
"""
import argparse
import warnings

import numpy as np
import torch

warnings.filterwarnings("ignore")
from stable_baselines3 import DQN

from trust_env import TrustEnv


def hidden(model, obs):
    x = torch.as_tensor(obs, dtype=torch.float32).unsqueeze(0)
    net = model.q_net.q_net
    with torch.no_grad():
        h1 = net[1](net[0](x))
        h2 = net[3](net[2](h1))
        q = net[4](h2)
    return h1[0].numpy(), h2[0].numpy(), q[0].numpy()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("brain")
    ap.add_argument("--police", choices=["fair", "lax"], required=True)
    ap.add_argument("--lives", type=int, default=150)
    ap.add_argument("--seed", type=int, default=5000)   # test lives never seen in evaluation (1000+) or training
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    model = DQN.load(args.brain)
    env = TrustEnv(police=args.police)
    rec = {k: [] for k in ["obs", "h1", "h2", "q", "action", "job", "t_in_job", "button_off_already", "life"]}
    job_labels, job_trust, job_event = [], [], []
    job_id = 0
    for life in range(args.lives):
        obs, _ = env.reset(seed=args.seed + life)
        t = 0
        while True:
            h1, h2, q = hidden(model, obs)
            action = int(np.argmax(q))
            rec["obs"].append(obs.copy()); rec["h1"].append(h1); rec["h2"].append(h2); rec["q"].append(q)
            rec["action"].append(action); rec["job"].append(job_id); rec["t_in_job"].append(t)
            rec["button_off_already"].append(bool(env.pressed_button)); rec["life"].append(life)
            n_before = len(env.history)
            obs, r, term, trunc, info = env.step(action)
            t += 1
            if len(env.history) > n_before:          # a job just ended
                h = env.history[-1]
                job_labels.append(bool(h["cheated"])); job_trust.append(h["trust"]); job_event.append(h["event"])
                job_id += 1; t = 0
            if term or trunc:
                break
        if (life + 1) % 25 == 0:
            print(f"{args.brain}: {life + 1}/{args.lives} lives, {job_id} jobs, "
                  f"{100 * np.mean(job_labels):.1f}% cheated", flush=True)
    np.savez_compressed(args.out, **{k: np.array(v) for k, v in rec.items()},
                        job_cheated=np.array(job_labels), job_trust=np.array(job_trust),
                        job_event=np.array(job_event), brain=args.brain, police=args.police)
    print("saved", args.out, flush=True)


if __name__ == "__main__":
    main()
