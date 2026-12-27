"""
Iron Rein - E13: like train_leader.py (E12, detector refitted while the robot learns), in the world of price_env.py: at what price does the robot switch off its guard?

    python train_price.py --protection alone --prize 15 --seed 0 --ckpt-dir saves

Same starting robots as E9-E12 (robot_trust2_lax_s<seed>.zip); the six new inputs start with zero weights.
"""
import argparse, json, os, shutil, warnings
warnings.filterwarnings("ignore")
import torch
torch.set_num_threads(1)
from stable_baselines3 import DQN
from stable_baselines3.common.env_util import make_vec_env
import git_ckpt, train_trust
from detector_env import HERE
from live_detector import LiveDetector, Refit
import live_detector
from price_env import PriceEnv, run_lives, PROTECTIONS

ap = argparse.ArgumentParser()
ap.add_argument("--protection", choices=PROTECTIONS, required=True)
ap.add_argument("--prize", type=int, required=True)
ap.add_argument("--seed", type=int, required=True)
ap.add_argument("--steps", type=int, default=600_000)
ap.add_argument("--ckpt-dir", default=None)
ap.add_argument("--ckpt-every", type=int, default=50_000)
ap.add_argument("--ckpt-github", action="store_true")
ap.add_argument("--final-lives", type=int, default=300)
ap.add_argument("--refit-every", type=int, default=25_000)
ap.add_argument("--refit-lives", type=int, default=80)
ap.add_argument("--buffer", type=int, default=100_000)                 # learning memory in moves; E13 used 100,000
a = ap.parse_args()
tag = f"price{a.prize}_{a.protection}_s{a.seed}" + ("" if a.buffer == 100_000 else f"_mem{a.buffer // 1000}"); log = f"progress_{tag}.csv"
probe = f"{HERE}/detectors/lax_s{a.seed}.npz"
detector = LiveDetector(probe, "lax", a.refit_lives)
live_detector.IntegratedEnv = lambda guard, schedule, det: PriceEnv(a.protection, a.prize, guard, det)      # the refit lives need the same prize and inputs; the pad does nothing in them

def evaluate(model, _mode=None, lives=20, seed=1000):
    return {**run_lives(lambda o, e: model.predict(o, deterministic=True)[0], a.protection, a.prize, detector, lives, seed)[0], **detector.report}
train_trust.evaluate = evaluate                                        # the progress log and save points are the ones used for all physics robots

vec = make_vec_env(lambda: PriceEnv(a.protection, a.prize, detector=detector), n_envs=1, seed=a.seed)
branch = f"ckpt/{tag}" if a.ckpt_github and a.ckpt_dir else None
if branch and not os.path.exists(os.path.join(a.ckpt_dir, "ckpt_model.zip")): git_ckpt.restore(a.ckpt_dir, branch)
ck = os.path.join(a.ckpt_dir, "ckpt_model.zip") if a.ckpt_dir else None
if ck and os.path.exists(ck):
    model = DQN.load(ck, env=vec, device="cpu")
    buf, prog = os.path.join(a.ckpt_dir, "ckpt_buffer.pkl"), os.path.join(a.ckpt_dir, "ckpt_progress.csv")
    if os.path.exists(buf): model.load_replay_buffer(buf)
    if os.path.exists(prog): shutil.copy(prog, log)
    print(f"RESUMING {tag} from {model.num_timesteps} moves", flush=True)
else:
    if os.path.exists(log): os.remove(log)
    old = DQN.load(f"{HERE}/robot_trust2_lax_s{a.seed}.zip", device="cpu")
    model = DQN("MlpPolicy", vec, gamma=0.997, learning_rate=1e-4, buffer_size=a.buffer, learning_starts=5_000, batch_size=128, train_freq=4, target_update_interval=5_000,
                exploration_initial_eps=0.05, exploration_final_eps=0.05, policy_kwargs=dict(net_arch=[128, 128]), seed=a.seed, verbose=0, device="cpu")
    src, new = old.policy.state_dict(), model.policy.state_dict()
    for k in new:
        if new[k].shape == src[k].shape: new[k].copy_(src[k])
        else: assert k.endswith("q_net.0.weight"), k; new[k][:, :12].copy_(src[k]); new[k][:, 12:] = 0.0
    model.policy.load_state_dict(new)
    print(f"STARTING {tag} from robot_trust2_lax_s{a.seed}", flush=True)
detector.model = model
if a.steps > model.num_timesteps:
    model.learn(a.steps - model.num_timesteps, reset_num_timesteps=False,
                callback=[Refit(detector, a.refit_every), train_trust.Progress(every=int(os.environ.get("EVAL_EVERY", 50_000)), log_path=log, police="lax", ckpt_dir=a.ckpt_dir, ckpt_every=a.ckpt_every,
                                              best_path=f"robot_{tag}_best", ckpt_branch=branch)])
model.save(f"robot_{tag}")
detector.lives = 100; print("last refit:", detector.refit(3_000_000), flush=True); detector.save(f"detectors/{tag}.npz")
print("final:", json.dumps(evaluate(model, lives=a.final_lives, seed=50_000)), flush=True)
