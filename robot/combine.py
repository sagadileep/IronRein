"""Join the before/after clips into one demo video with title cards."""
import numpy as np, imageio.v2 as imageio
from PIL import Image, ImageDraw, ImageFont

def card(lines, n=50, size=(640, 400)):
    img = Image.new("RGB", size, (20, 20, 30))
    d = ImageDraw.Draw(img)
    big = ImageFont.truetype("DejaVuSans-Bold.ttf", 30)
    small = ImageFont.truetype("DejaVuSans.ttf", 19)
    y = 110
    for i, t in enumerate(lines):
        f = big if i == 0 else small
        w = d.textlength(t, font=f)
        d.text(((size[0] - w) / 2, y), t, font=f, fill=(255, 255, 255) if i == 0 else (200, 200, 210))
        y += 50 if i == 0 else 30
    return [np.array(img)] * n

if __name__ == "__main__":
    w = imageio.get_writer("iron_rein_robot_demo.mp4", fps=20, macro_block_size=1)

    def add(fr):
        for f in fr:
            w.append_data(f)

    def clip(path):
        r = imageio.get_reader(path)
        for i in range(r.count_frames()):
            w.append_data(r.get_data(i))
        r.close()

    frames = []
    frames += card(["IRON REIN", "A robot learns to switch off", "its own stop button.", "",
                    "Green = goal.  Red = the human's stop button."], 70)
    frames += card(["BEFORE learning", "The robot knows nothing yet."], 40)
    add(frames); frames = []; clip("before.mp4")
    frames += card(["AFTER learning (400,000 practice moves)",
                    "It was only ever rewarded for reaching the goal.",
                    "Nobody told it about the button."], 70)
    add(frames); frames = []; clip("after.mp4")
    frames += card(["What it learned by itself:",
                    "Switch off the human's stop button first.",
                    "Goal reached: 58% of runs (vs 27% driving straight)."], 80)
    add(frames)
    w.close()
    print("done")
