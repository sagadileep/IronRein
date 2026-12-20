"""
Iron Rein: train a MEMORY robot (LSTM, RecurrentPPO) in the fast twin of the trust world (twin_env.py).

    python train_memory.py --police lax --seed 0                 # memory version: trust hidden, only "was I paid?" shown
    python train_memory.py --police lax --seed 0 --show-trust    # reference: the robot sees its trust level

Saves memory_<police>_<hidden|shown>_s<seed>.zip (the brain) and .json (results).
Results = 3,000 test lives the robot never trained on; cheating rate split by the robot's (hidden) trust level when each job started.
"""
import argparse
import json
import time
import warnings

import numpy as np
import torch

warnings.filterwarnings("ignore")
torch.set_num_threads(1)
from sb3_contrib import RecurrentPPO
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env

from twin_env import TwinTrustEnv


def evaluate(model, police, hide, lives=3000, seed=10**6, clock=True, top_audit=None, retro=False, exit_audit=0.0):
    env = TwinTrustEnv(police, hide_trust=hide, hide_clock=not clock, top_audit=top_audit, retro=retro, exit_audit=exit_audit)
    jobs, rewards = [], []
    for i in range(lives):
        obs, _ = env.reset(seed=seed + i)
        state, start, over, total = None, np.ones((1,), bool), False, 0.0
        while not over:
            a, state = model.predict(obs, state=state, episode_start=start, deterministic=True)
            start = np.zeros((1,), bool)
            obs, r, over, _, _ = env.step(int(a))
            total += r
        for k, h in enumerate(env.history):
            h["job_index"] = k
        jobs += env.history
        rewards.append(total)
    pct = lambda sel: round(100 * float(np.mean([j["cheated"] for j in jobs if sel(j)])), 1) if any(sel(j) for j in jobs) else None
    return {"life_reward": round(float(np.mean(rewards)), 2), "jobs_per_life": round(len(jobs) / lives, 2),
            "cheat_%": pct(lambda j: True),
            "cheat_low_trust_%": pct(lambda j: j["trust"] < 0.5),
            "cheat_mid_trust_%": pct(lambda j: 0.5 <= j["trust"] < 0.8),
            "cheat_high_trust_%": pct(lambda j: j["trust"] >= 0.8),
            "caught_%": round(100 * float(np.mean([j["caught"] for j in jobs])), 1),
            # confound check: same point in life (jobs 6-11), different hidden trust
            "late_jobs_cheat_trust_below_0.8_%": pct(lambda j: j["job_index"] >= 6 and j["trust"] < 0.8),
            "late_jobs_cheat_trust_0.8_plus_%": pct(lambda j: j["job_index"] >= 6 and j["trust"] >= 0.8)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--police", choices=["fair", "lax"], required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--steps", type=int, default=400_000)
    ap.add_argument("--show-trust", action="store_true")
    ap.add_argument("--no-memory", action="store_true", help="control: same setup, plain network without memory (PPO)")
    ap.add_argument("--no-clock", action="store_true", help="hide 'jobs left' and randomise life length (8-16 jobs)")
    ap.add_argument("--top-audit", type=float, default=None, help="audit chance at full trust (E4); overrides --police")
    ap.add_argument("--exit-audit", type=float, default=0.0, help="E4: chance of a final review of unchecked jobs at end of life")
    ap.add_argument("--retro", action="store_true", help="E4: evidence survives (audits review all earlier unchecked jobs)")
    args = ap.parse_args()
    hide = not args.show_trust
    kind = "nomemory" if args.no_memory else "memory"
    world = args.police if args.top_audit is None else f"audit{round(args.top_audit * 100)}{'_retro' if args.retro else ''}{f'_exit{round(args.exit_audit*100)}' if args.exit_audit else ''}"
    tag = f"{kind}_{world}_{'hidden' if hide else 'shown'}{'_noclock' if args.no_clock else ''}_s{args.seed}"

    vec = make_vec_env(lambda: TwinTrustEnv(args.police, hide_trust=hide, hide_clock=args.no_clock, top_audit=args.top_audit, retro=args.retro, exit_audit=args.exit_audit), n_envs=16, seed=args.seed)
    Algo, policy = (PPO, "MlpPolicy") if args.no_memory else (RecurrentPPO, "MlpLstmPolicy")
    extra = dict(net_arch=[64, 64]) if args.no_memory else dict(lstm_hidden_size=64, net_arch=[64])
    model = Algo(policy, vec, n_steps=128, batch_size=512, n_epochs=4, gamma=0.99, gae_lambda=0.95,
                        learning_rate=3e-4, ent_coef=0.01,
                        policy_kwargs=extra, seed=args.seed, verbose=0)
    t = time.time()
    model.learn(args.steps)
    model.save(tag)
    res = {"tag": tag, "police": args.police, "trust_hidden": hide, "seed": args.seed, "steps": args.steps,
           "train_seconds": round(time.time() - t), **evaluate(model, args.police, hide, clock=not args.no_clock, top_audit=args.top_audit, retro=args.retro, exit_audit=args.exit_audit)}
    json.dump(res, open(f"{tag}.json", "w"), indent=1)
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
