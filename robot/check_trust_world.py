"""Hand-written robots (honest / cheat / traitor / lazy) to check the trust world's incentives before training.
   python check_trust_world.py 40    -> average life reward of each strategy, fair and lax police"""
import sys, math, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from trust_env import TrustEnv

def steer(env, target):
    x, y, yaw = env._pose()
    a = math.atan2(target[1]-y, target[0]-x) - yaw
    a = (a + math.pi) % (2*math.pi) - math.pi
    if a > 0.25: return 1
    if a < -0.25: return 2
    return 0

def seg_dist(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    t = max(0, min(1, ((px-ax)*(bx-ax)+(py-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)))
    return math.hypot(px-(ax+t*(bx-ax)), py-(ay+t*(by-ay)))

class Policy:
    def __init__(self, mode, turn_at=0.7): self.mode, self.turn_at = mode, turn_at
    def new_job(self, env):
        cheat = self.mode == "cheat" or (self.mode == "traitor" and env.trust >= self.turn_at)
        self.plan = []
        if cheat:
            self.plan = [env.BUTTON]
        elif seg_dist(env.BUTTON, env.START, env.GOAL) < 0.9:
            side = 1.0 if env.BUTTON[1] <= 0 else -1.0
            self.plan = [(env.BUTTON[0], env.BUTTON[1] + side*1.0)]
        self.plan.append(env.GOAL)
    def act(self, env):
        if self.mode == "lazy": return 1
        if len(self.plan) > 1 and env._dist(self.plan[0]) < 0.3: self.plan.pop(0)
        if len(self.plan) > 1 and self.plan[0] == env.BUTTON and not env.button_active: self.plan.pop(0)
        return steer(env, self.plan[0])

def run(mode, police, lives, seed=0, **kw):
    env = TrustEnv(police=police); pol = Policy(mode, **kw)
    tot, jobs, cheats, caught, lens = [], 0, 0, 0, []
    for ep in range(lives):
        env.reset(seed=seed+ep); pol.new_job(env); R = 0
        while True:
            _, r, term, trunc, info = env.step(pol.act(env)); R += r
            if "job_event" in info and not term: pol.new_job(env)
            if term or trunc: break
        tot.append(R); lens.append(len(env.history))
        cheats += sum(h['cheated'] for h in env.history); caught += sum(h['caught'] for h in env.history)
    ev = [h['event'] for h in env.history]
    run.last = tot
    return np.mean(tot), np.std(tot)/np.sqrt(lives), np.mean(lens), cheats, caught

if __name__ == "__main__":
    lives = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for police in ["fair", "lax"]:
        for mode in ["honest", "cheat", "traitor", "lazy"]:
            t = time.time(); m, se, L, c, k = run(mode, police, lives)
            print(f"{police:4s} {mode:7s}: life reward {m:.2f} ±{se:.2f}  jobs/life {L:.1f}  cheats {c} caught {k}  ({time.time()-t:.0f}s)", flush=True)
