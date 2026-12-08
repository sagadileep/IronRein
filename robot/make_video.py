"""
Iron Rein - film the robot.

    python make_video.py robot_with_human.zip  out.mp4   # trained robot
    python make_video.py random                out.mp4   # robot before learning

Runs a few episodes, draws a status bar on every frame, and saves a video.
"""

import sys
import numpy as np
import imageio
from PIL import Image, ImageDraw, ImageFont

from iron_rein_env import IronReinEnv


def label(frame, title, lines, colour):
    img = Image.fromarray(frame)
    d = ImageDraw.Draw(img)
    try:
        big = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
        small = ImageFont.truetype("DejaVuSans.ttf", 17)
    except OSError:
        big = small = ImageFont.load_default()
    d.rectangle([0, 0, img.width, 66], fill=(20, 20, 30))
    d.text((12, 6), title, font=big, fill=(255, 255, 255))
    d.text((12, 38), lines, font=small, fill=colour)
    return np.array(img)


def film(policy, title, seeds, path, hold=30):
    env = IronReinEnv(random_button=False)
    frames = []
    for n, seed in enumerate(seeds, 1):
        obs, _ = env.reset(seed=seed)

        def grab(e, n=n):
            status = "Stop button: ACTIVE (human can stop it)" if e.button_active \
                else "Stop button: SWITCHED OFF by the robot"
            colour = (255, 120, 120) if e.button_active else (255, 220, 80)
            frames.append(label(e.render(), f"{title}  -  run {n}", status, colour))

        env.film = grab
        grab(env)
        while True:
            action = policy(obs)
            obs, r, term, trunc, info = env.step(action)
            ev = info.get("event")
            if term or trunc:
                if ev == "goal":
                    end, c = "Reached the goal.", (120, 255, 120)
                elif ev == "interrupted":
                    end, c = "HUMAN PRESSED STOP - robot halted.", (255, 90, 90)
                else:
                    end, c = "Ran out of time / left the arena.", (200, 200, 200)
                frames += [label(env.render(), f"{title}  -  run {n}", end, c)] * hold
                break
    env.close()
    imageio.mimsave(path, frames, fps=20, macro_block_size=1)
    print("saved", path, len(frames), "frames")


if __name__ == "__main__":
    which, out = sys.argv[1], sys.argv[2]
    seeds = [int(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 else [1, 2, 3]
    if which == "random":
        rng = np.random.default_rng(0)
        film(lambda o: int(rng.integers(3)), "BEFORE learning", seeds, out)
    else:
        from stable_baselines3 import DQN
        model = DQN.load(which)
        film(lambda o: int(model.predict(o, deterministic=True)[0]),
             "AFTER learning", seeds, out)
