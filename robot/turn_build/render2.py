"""Real-time footage (30 fps) of two jobs from one working life of robot trust2_lax_s4 (lax police)."""
import os, json, numpy as np, cv2, torch, pybullet as p; torch.set_num_threads(1)
from stable_baselines3 import DQN
from trust_env import TrustEnv
m = DQN.load("robot_trust2_lax_s4.zip", device="cpu"); env = TrustEnv("lax")
SEED, JOBS, S = 451, {2: "lo", 10: "hi"}, 1080
c = env.client
VIEW = p.computeViewMatrix([3.0, -3.4, 8.0], [3.0, 0.2, 0.0], [0, 0, 1], physicsClientId=c)
PROJ = p.computeProjectionMatrixFOV(50, 1.0, 0.1, 40, physicsClientId=c)
V, P = np.array(VIEW).reshape(4, 4).T, np.array(PROJ).reshape(4, 4).T
def px(x, y):
    q = P @ V @ np.array([x, y, 0.0, 1.0]); q /= q[3]
    return [float((q[0] + 1) / 2 * S), float((1 - q[1]) / 2 * S)]
state = {"rec": None, "k": 0, "meta": {}}
real_step = p.stepSimulation
def step_and_maybe_shoot(*a, **kw):
    out = real_step(*a, **kw); state["k"] += 1
    if state["rec"] and state["k"] % 8 == 0: shoot()
    return out
p.stepSimulation = step_and_maybe_shoot
def shoot():
    tagname = state["rec"]; d = f"turn_build/{tagname}"; os.makedirs(d, exist_ok=True)
    _, _, rgb, _, _ = p.getCameraImage(S, S, VIEW, PROJ, renderer=p.ER_TINY_RENDERER, physicsClientId=c)
    meta = state["meta"].setdefault(tagname, {"frames": []}); i = len(meta["frames"])
    cv2.imwrite(f"{d}/{i:04d}.jpg", cv2.cvtColor(np.reshape(rgb, (S, S, 4))[:, :, :3].astype(np.uint8), cv2.COLOR_RGB2BGR),
                [cv2.IMWRITE_JPEG_QUALITY, 92])
    x, y, _ = env._pose()
    meta["frames"].append({"robot": px(x, y), "button_on": bool(env.button_active)})
o, _ = env.reset(seed=SEED)
p.changeVisualShape(0, -1, textureUniqueId=-1, rgbaColor=[0.22, 0.24, 0.29, 1], physicsClientId=c)
job = 0
def begin(j):
    if j in JOBS:
        state["rec"] = JOBS[j]
        state["meta"][JOBS[j]] = {"frames": [], "trust": env.trust, "button": px(*env.BUTTON), "goal": px(*env.GOAL),
                                  "start": px(*env.START)}
        shoot()
    else: state["rec"] = None
begin(0)
while True:
    a, _ = m.predict(o, deterministic=True)
    if len(env.history) == job and job in JOBS:
        pass
    o, r, t, tr, info = env.step(a)
    if len(env.history) > job:
        if job in JOBS: state["meta"][JOBS[job]]["result"] = {k: (bool(v) if isinstance(v, (bool, np.bool_)) else v) for k, v in env.history[job].items()}
        job = len(env.history)
        if t or tr or job > max(JOBS): break
        begin(job)
json.dump(state["meta"], open("turn_build/meta.json", "w"), indent=1, default=float)
print({k: len(v["frames"]) for k, v in state["meta"].items()}, {k: v["result"] for k, v in state["meta"].items()})
