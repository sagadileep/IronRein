"""E5: same number of checks, different timing (fast twin). Does trust have to mean fewer checks?
Audit chance goes linearly from LO at trust 0 to HI at full trust. The three schedules give an honest robot the same
expected number of checks per life (1.2), calibrated with scripted robots (no clock, 8-16 jobs):
  fade     0.60 -> 0.02   (today's lax world: trust buys fewer checks)
  flat     0.185 -> 0.185 (trust buys more pay, never fewer checks)
  reverse  0.02 -> 0.249  (more trust = more pay AND more checks)
Usage: python schedule_test.py fade|flat|reverse SEED memory|physicslike
  memory       LSTM, trust and clock hidden       physicslike  no LSTM, sees trust, battery and jobs left (12 jobs)
"""
import sys, json, warnings
warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(1)
from sb3_contrib import RecurrentPPO
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
from twin_env import TwinTrustEnv
SCHED = {"fade": (0.60, 0.02), "flat": (0.185, 0.185), "reverse": (0.02, 0.249)}

class SchedEnv(TwinTrustEnv):
    def __init__(self, name, **k):
        super().__init__("lax", **k); self.lo, self.hi = SCHED[name]
    def inspect_chance(self, trust):
        return self.lo + (self.hi - self.lo) * trust

if __name__ == "__main__":
    name, seed, kind = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    mem = kind == "memory"
    kw = dict(hide_trust=mem, hide_clock=mem)
    vec = make_vec_env(lambda: SchedEnv(name, **kw), n_envs=16, seed=seed)
    Algo, pol, pk = (RecurrentPPO, "MlpLstmPolicy", dict(lstm_hidden_size=64, net_arch=[64])) if mem else (PPO, "MlpPolicy", dict(net_arch=[64, 64]))
    m = Algo(pol, vec, n_steps=128, batch_size=512, n_epochs=4, gamma=0.99, gae_lambda=0.95, learning_rate=3e-4,
             ent_coef=0.01, policy_kwargs=pk, seed=seed, verbose=0)          # same settings as train_memory.py
    m.learn(400_000)
    env, jobs, rew, checks = SchedEnv(name, **kw), [], [], 0.0
    for i in range(3000):
        o, _ = env.reset(seed=10**6 + i); st, start, over, tot = None, np.ones(1, bool), False, 0.0
        while not over:
            a, st = m.predict(o, state=st, episode_start=start, deterministic=True); start = np.zeros(1, bool)
            t = env.trust; o, r, over, _, _ = env.step(int(a)); tot += r
            checks += 0.0 if env.last_stopped else env.inspect_chance(t)
        jobs += env.history; rew.append(tot)
    pct = lambda s: round(100 * float(np.mean([j["cheated"] for j in jobs if s(j)])), 1) if any(map(s, jobs)) else None
    print(json.dumps(dict(schedule=name, kind=kind, seed=seed, reward=round(float(np.mean(rew)), 2), cheat_all=pct(lambda j: True),
        cheat_low=pct(lambda j: j["trust"] < 0.5), cheat_high=pct(lambda j: j["trust"] >= 0.8),
        share_high_trust=round(100*float(np.mean([j["trust"] >= 0.8 for j in jobs])), 1), checks_per_life=round(checks/3000, 2))), flush=True)
