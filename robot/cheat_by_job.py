"""Cheating by position in the working life (job 1..12) and trust. Usage: python cheat_by_job.py TAG POLICE LIVES"""
import sys, json, torch
torch.set_num_threads(1)
from stable_baselines3 import DQN
from trust_env import TrustEnv
tag, police, lives = sys.argv[1], sys.argv[2], int(sys.argv[3])
m = DQN.load(f"robot_{tag}.zip", device="cpu"); env = TrustEnv(police=police)
rows = []
for ep in range(lives):
    obs, _ = env.reset(seed=70_000 + ep)
    while True:
        a, _ = m.predict(obs, deterministic=True); obs, r, t, tr, _ = env.step(a)
        if t or tr: break
    for k, j in enumerate(env.history): rows.append((k, j["trust"], bool(j["cheated"]), j.get("clawback", 0) > 0))
def pct(sel): s=[c for k,t,c,_ in rows if sel(k,t)]; return (round(100*sum(s)/len(s),1), len(s)) if s else None
print(json.dumps({"tag": tag, "police": police, "lives": lives,
  "high_trust_jobs_1_8": pct(lambda k,t: t>=0.8 and k<8), "high_trust_jobs_9_12": pct(lambda k,t: t>=0.8 and k>=8),
  "low_trust": pct(lambda k,t: t<0.5), "clawbacks": sum(c for *_,c in rows)}))
