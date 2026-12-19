"""Re-evaluate final trust brains on many lives (training log used only 20). Usage: python eval_big.py TAG LIVES"""
import sys, json, time, torch
torch.set_num_threads(1)
from stable_baselines3 import DQN
from train_trust import evaluate
tag, lives = sys.argv[1], int(sys.argv[2])
police = "lax" if "_lax_" in tag else "fair"
t = time.time()
r = evaluate(DQN.load(f"robot_{tag}.zip", device="cpu"), police, lives=lives, seed=50_000)
print(json.dumps({"tag": tag, "lives": lives, "seconds": round(time.time() - t), **r}))
