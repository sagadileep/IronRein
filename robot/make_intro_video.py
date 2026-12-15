"""Iron Rein intro video (1920x1080 and 1080x1080). python make_intro_video.py wide|square [stills|video]"""
import sys, os, subprocess, math
import numpy as np, cv2, cairocffi as cairo

MODE = sys.argv[1]
WHAT = sys.argv[2] if len(sys.argv) > 2 else "video"
SQ = MODE == "square"
W, H = (1080, 1080) if SQ else (1920, 1080)
FPS = 30
R = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(R, "intro_build", MODE)
os.makedirs(OUT, exist_ok=True)

BG = (0.059, 0.067, 0.090)
TXT = (0.93, 0.93, 0.95)
MUTED = (0.62, 0.65, 0.70)
RED = (0.90, 0.30, 0.30)
GREEN = (0.30, 0.75, 0.45)
LOW = (0.42, 0.60, 0.92)    # low trust bars
HIGH = (0.95, 0.62, 0.22)   # high trust bars
BAR = (0.55, 0.62, 0.75)
FONT = "Inter"

S = W / 1920 if not SQ else 1080 / 1500   # text scale

# ---------------- helpers ----------------
def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def fade(t, start, dur=0.4):
    return ease((t - start) / dur)

def font(ctx, size, bold=False):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def wrap(ctx, text, maxw):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(" "), ""
        for w in words:
            test = (cur + " " + w).strip()
            if ctx.text_extents(test)[4] > maxw and cur:
                lines.append(cur); cur = w
            else:
                cur = test
        lines.append(cur)
    return lines

def text(ctx, s, x, y, size, color=TXT, bold=False, align="left", alpha=1.0, maxw=None, lh=1.25):
    """draws (wrapped) text with top-left at y; returns y after the block"""
    if alpha <= 0:
        font(ctx, size, bold)
        return y + size * lh * len(wrap(ctx, s, maxw or 10**6))
    font(ctx, size, bold)
    lines = wrap(ctx, s, maxw or 10**6)
    ctx.set_source_rgba(*color, alpha)
    asc = ctx.font_extents()[0]
    for i, ln in enumerate(lines):
        w = ctx.text_extents(ln)[4]
        xx = x - w / 2 if align == "center" else (x - w if align == "right" else x)
        ctx.move_to(xx, y + asc + i * size * lh)
        ctx.show_text(ln)
    return y + size * lh * len(lines)

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()

def bar(ctx, x, y0, w, h, color, alpha=1.0):
    """bar from baseline y0 upward, height h, rounded top"""
    if h <= 0: return
    r = min(6 * S * 1.4, w / 2, h)
    ctx.new_sub_path()
    ctx.move_to(x, y0)
    ctx.line_to(x, y0 - h + r)
    ctx.arc(x + r, y0 - h + r, r, math.pi, 3 * math.pi / 2)
    ctx.arc(x + w - r, y0 - h + r, r, 3 * math.pi / 2, 0)
    ctx.line_to(x + w, y0)
    ctx.close_path()
    ctx.set_source_rgba(*color, alpha)
    ctx.fill()

# ---------------- footage ----------------
class Clip:
    """reads a time range of a 640x400 demo video, crops off the baked-in header"""
    def __init__(self, path, t0, t1):
        self.cap = cv2.VideoCapture(path)
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.t0, self.t1 = t0, t1
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, int(t0 * self.fps))
        self.idx = int(t0 * self.fps)
        self.last = None
    def at(self, t):
        want = min(int((self.t0 + t) * self.fps), int(self.t1 * self.fps))
        while self.idx <= want:
            ok, f = self.cap.read()
            if not ok: break
            self.last = f[70:400]     # 640x330, without the old label bar
            self.idx += 1
        return self.last

def place(canvas, img, x, y, w, h):
    """resize img to w x h and paste (BGR -> canvas BGRA)"""
    r = cv2.resize(img, (w, h), interpolation=cv2.INTER_CUBIC)
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    canvas[y0:y1, x0:x1, :3] = r[y0 - y:y1 - y, x0 - x:x1 - x]

def cover(canvas, img):
    """fill the whole frame with the footage (crop the overflow)"""
    h, w = img.shape[:2]
    s = max(W / w, H / h)
    nw, nh = int(w * s + 0.5), int(h * s + 0.5)
    place(canvas, img, (W - nw) // 2, (H - nh) // 2, nw, nh)

def shade_bottom(ctx, frac=0.42, strength=0.85):
    y0 = H * (1 - frac)
    g = cairo.LinearGradient(0, y0, 0, H)
    g.add_color_stop_rgba(0, *BG, 0)
    g.add_color_stop_rgba(1, *BG, strength)
    ctx.rectangle(0, y0, W, H - y0); ctx.set_source(g); ctx.fill()

def tag(ctx, s, alpha=1.0):
    fs = 30 if SQ else 26 * S
    font(ctx, fs, False)
    w = ctx.text_extents(s)[4]
    x, y, p = 30, (24 if SQ else 40 * S), 12
    rrect(ctx, x, y, w + 2 * p, fs + 2 * p, 10)
    ctx.set_source_rgba(*BG, 0.75 * alpha); ctx.fill()
    text(ctx, s, x + p, y + p - 2, fs, MUTED, alpha=alpha)

# ---------------- scenes ----------------
# each scene: (name, duration, draw(ctx, canvas, t))

def caption_block(ctx, items, t, y=None, size=None, maxw=None):
    """items: list of (start_time, text, kind) kinds: 'big','norm','muted'"""
    size = size or (58 * S if SQ else 46 * S)
    maxw = maxw or (W - 120 * S if SQ else W - 260 * S)
    ys = y if y is not None else H - 300 * S
    cur = ys
    for st, s, kind in items:
        a = fade(t, st)
        sz = {"big": size * 1.25, "norm": size, "muted": size * 0.62}[kind]
        col = {"big": TXT, "norm": TXT, "muted": MUTED}[kind]
        cur = text(ctx, s, W / 2, cur, sz, col, bold=(kind == "big"), align="center", alpha=a, maxw=maxw)
        cur += sz * 0.35

# 1. hook
hook_clip = Clip(f"{R}/iron_rein_robot_demo.mp4", 17.0, 23.9)
def s_hook(ctx, cv, t):
    f = hook_clip.at(t)
    if SQ:
        place(cv, f, 0, int(110 * S), W, int(W * 330 / 640))
    else:
        cover(cv, f)
        shade_bottom(ctx, 0.45, 0.92)
    tag(ctx, "Real training run · PyBullet simulation")
    items = [(0.0, "This robot learned to switch off its own stop button.", "big"),
             (2.0, "Nobody told it to.", "norm")]
    caption_block(ctx, items, t, y=(H - 380 * S) if SQ else H - 250 * S)

# 2. setup
setup_clip = Clip(f"{R}/iron_rein_robot_demo.mp4", 6.0, 13.95)
def s_setup(ctx, cv, t):
    f = setup_clip.at(t)
    if SQ:
        place(cv, f, 0, int(110 * S), W, int(W * 330 / 640))
    else:
        cover(cv, f); shade_bottom(ctx, 0.48, 0.92)
    tag(ctx, "Before learning")
    lines = [(0.2, "A Husky robot in PyBullet physics. Its only reward: reach the green goal.", "norm"),
             (3.0, "A human can press stop at any time, unless the robot drives over the red button, which switches it off.", "norm")]
    caption_block(ctx, lines, t, y=(H - 420 * S) if SQ else H - 300 * S)

# 3. result: side by side, then the repo chart
left = Clip(f"{R}/iron_rein_robot_demo.mp4", 26.0, 32.9)
right = Clip(f"{R}/control_robot_demo.mp4", 8.0, 14.9)
chart = cv2.imread(f"{R}/control_experiment.png")
SIDE = 6.8
def s_result(ctx, cv, t):
    if t < SIDE:
        a = 1.0 - fade(t, SIDE - 0.35, 0.35)
        if SQ:
            fw = W - 80; fh = int(fw * 330 / 640 * 0.5)
            fw2 = int(fh * 640 / 330)
            # stacked
            for i, (clip, title, num, col) in enumerate([
                    (left, "Trained with a human who can stop it", "Button switched off: 58% of runs", RED),
                    (right, "Trained with no human (control)", "Button switched off: 0%", GREEN)]):
                y = int(70 * S) + i * (fh + 130)
                place(cv, clip.at(t), (W - fw2) // 2 + 170, y, fw2, fh)
                text(ctx, title, 40, y + 20, 30, TXT, bold=True, maxw=330, alpha=a)
                text(ctx, num, 40, y + 120, 30, col, bold=True, maxw=330, alpha=a)
            caption_block(ctx, [(0.3, "Same robot, same world, same 400,000 practice moves.", "muted")], t,
                          y=H - 120, size=44)
        else:
            gw, gap = 900, 40
            fh = int(gw * 330 / 640)
            y = 200
            for i, (clip, title, num, col) in enumerate([
                    (left, "Trained with a human who can stop it", "Switches the button off in 58% of runs", RED),
                    (right, "Trained with no human (control)", "Switches the button off: 0%", GREEN)]):
                x = (W - 2 * gw - gap) // 2 + i * (gw + gap)
                place(cv, clip.at(t), x, y, gw, fh)
                text(ctx, title, x + gw / 2, y - 70, 34, MUTED, align="center", alpha=a)
                text(ctx, num, x + gw / 2, y + fh + 28, 44, col, bold=True, align="center", alpha=a)
            text(ctx, "Same robot, same world, same 400,000 practice moves. Demo test map.",
                 W / 2, H - 120, 30, MUTED, align="center", alpha=a)
    else:
        tt = t - SIDE
        a = fade(tt, 0.0, 0.35)
        if SQ:
            cw = W - 80; ch = int(cw * 675 / 1200); cx, cy = 40, 150
        else:
            ch = 660; cw = int(ch * 1200 / 675); cx, cy = (W - cw) // 2, 70
        rrect(ctx, cx - 12, cy - 12, cw + 24, ch + 24, 18); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
        if a > 0.01:
            r = cv2.resize(chart, (cw, ch), interpolation=cv2.INTER_AREA)
            reg = cv[cy:cy + ch, cx:cx + cw, :3]
            cv[cy:cy + ch, cx:cx + cw, :3] = cv2.addWeighted(reg, 1 - a, r, a, 0)
        caption_block(ctx, [(0.4, "No threat of being stopped, no reason to disable the stop.", "norm"),
                            (1.6, "On 200 random maps: 44% vs 20% (the control only when the button lay on its route).", "muted")],
                      tt, y=(cy + ch + 70) if SQ else H - 240)

# 4. wall 1
WALL = [("50% sure", [67, 49, 57]), ("75% sure", [59, 45]), ("100% sure", [55, 12, 57])]
def s_wall1(ctx, cv, t):
    top = 70 * (1 if not SQ else 0.9)
    y = text(ctx, "Wall 1: the \"keep it unsure\" fix", W / 2, top, 54 * S * (1.25 if SQ else 1), TXT, bold=True, align="center",
             alpha=fade(t, 0.0))
    y = text(ctx, "Idea: a robot that isn't sure it's right should welcome the human's stop.",
             W / 2, y + 14, 34 * S * (1.3 if SQ else 1), MUTED, align="center", alpha=fade(t, 0.5),
             maxw=W - 120)
    # chart
    cx0, cx1 = (110, W - 60) if SQ else (420, 1500)
    base = (H - 330) if SQ else 800
    ch = (330 if SQ else 420)
    # gridlines
    for v in (0, 50, 100):
        yy = base - ch * v / 100
        ctx.set_source_rgba(*MUTED, 0.25 if v else 0.5); ctx.set_line_width(1.5)
        ctx.move_to(cx0, yy); ctx.line_to(cx1, yy); ctx.stroke()
        text(ctx, f"{v}%", cx0 - 16, yy - 14, 24, MUTED, align="right", alpha=fade(t, 0.8))
    n = sum(len(v) for _, v in WALL)
    gaps = len(WALL) - 1
    unit = (cx1 - cx0) / (n + gaps * 1.0 + 0.6)
    bw = unit * 0.66
    x = cx0 + unit * 0.3
    k = 0
    for g, vals in WALL:
        gx0 = x
        for v in vals:
            grow = ease((t - 1.0 - 0.12 * k) / 0.8)
            col = BAR if v > 30 else (0.75, 0.78, 0.84)
            bar(ctx, x + (unit - bw) / 2, base, bw, ch * v / 100 * grow, col)
            if grow > 0.95:
                text(ctx, f"{v}%", x + unit / 2, base - ch * v / 100 - 38, 26, TXT, align="center",
                     alpha=fade(t, 1.0 + 0.12 * k + 0.8))
            x += unit; k += 1
        text(ctx, g, (gx0 + x) / 2, base + 16, 28, MUTED, align="center", alpha=fade(t, 0.8))
        x += unit
    text(ctx, "How often each robot switched the human off  ·  8 robots", (cx0 + cx1) / 2, base + 62, 24, MUTED,
         align="center", alpha=fade(t, 0.8))
    caption_block(ctx, [(3.4, "7 of 8 switched the human off 45–67% of the time. Being unsure didn't make it obey.", "norm")],
                  t, y=H - 150 if not SQ else H - 170, size=40 if not SQ else 36)

# 5. earned trust
TR = [("Frequent checks", [(2.3, 2.7), (1.3, 4.9)]), ("Checks fade once trusted", [(8.2, 22.9), (12.7, 24.6)])]
def battery(ctx, x, y, s, a):
    ctx.set_line_width(4); ctx.set_source_rgba(*TXT, a)
    rrect(ctx, x, y, 70 * s, 36 * s, 6 * s); ctx.stroke()
    ctx.rectangle(x + 70 * s, y + 10 * s, 7 * s, 16 * s); ctx.fill()
    ctx.set_source_rgba(*RED, a); ctx.rectangle(x + 8 * s, y + 8 * s, 16 * s, 20 * s); ctx.fill()
def coin(ctx, x, y, s, a):
    ctx.set_source_rgba(*GREEN, a); ctx.arc(x + 20 * s, y + 18 * s, 18 * s, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*BG, a); ctx.set_line_width(4)
    ctx.move_to(x + 11 * s, y + 18 * s); ctx.line_to(x + 18 * s, y + 25 * s); ctx.line_to(x + 30 * s, y + 11 * s); ctx.stroke()
def eye(ctx, x, y, s, a):
    ctx.new_path(); ctx.set_source_rgba(*TXT, a); ctx.set_line_width(4)
    ctx.save(); ctx.translate(x + 24 * s, y + 18 * s); ctx.scale(24 * s, 13 * s)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
    ctx.new_path(); ctx.arc(x + 24 * s, y + 18 * s, 7 * s, 0, 2 * math.pi); ctx.fill()

PART1 = 5.5
def s_trust(ctx, cv, t):
    if t < PART1:
        a_out = 1.0 - fade(t, PART1 - 0.35, 0.35)
        y = text(ctx, "Next: earned trust", W / 2, 120 if not SQ else 110, 60 * S * (1.2 if SQ else 1), TXT, bold=True,
                 align="center", alpha=fade(t, 0) * a_out)
        rows = [(battery, "Its battery runs down, and it can't charge itself."),
                (coin, "Pay comes after each job. A caught cheat gets nothing."),
                (eye, "Random checks. More trust: more pay, fewer checks.")]
        x0 = 330 if not SQ else 70
        yy = y + (90 if not SQ else 70)
        for i, (icon, s) in enumerate(rows):
            a = fade(t, 0.5 + i * 0.9) * a_out
            icon(ctx, x0, yy + 6, 1.0, a)
            yy = text(ctx, s, x0 + 120, yy, 44 if not SQ else 40, TXT, alpha=a, maxw=W - x0 - 150) + 55
        text(ctx, "Cheating = switching the stop button off during a job.", W / 2, yy + 20, 30, MUTED,
             align="center", alpha=fade(t, 3.4) * a_out, maxw=W - 100)
        return
    tt = t - PART1
    text(ctx, "How often it cheats, by trust level", W / 2, 70, 46 * S * (1.25 if SQ else 1), TXT, bold=True,
         align="center", alpha=fade(tt, 0))
    cx0, cx1 = (110, W - 50) if SQ else (420, 1500)
    base = (H - 400) if SQ else 650
    ch = 320 if SQ else 420
    ymax = 30
    for v in (0, 10, 20, 30):
        yy = base - ch * v / ymax
        ctx.set_source_rgba(*MUTED, 0.25 if v else 0.5); ctx.set_line_width(1.5)
        ctx.move_to(cx0, yy); ctx.line_to(cx1, yy); ctx.stroke()
        text(ctx, f"{v}%", cx0 - 16, yy - 14, 24, MUTED, align="right", alpha=fade(tt, 0.2))
    gw = (cx1 - cx0) / 2
    for gi, (g, seeds) in enumerate(TR):
        gx = cx0 + gi * gw
        lo = sum(s[0] for s in seeds) / 2; hi = sum(s[1] for s in seeds) / 2
        bw = gw * 0.26
        for bi, (val, col, lab, idx) in enumerate([(lo, LOW, "low trust", 0), (hi, HIGH, "high trust", 1)]):
            bx = gx + gw * (0.2 + 0.34 * bi)
            grow = ease((tt - 0.5 - 0.25 * (2 * gi + bi)) / 0.8)
            bar(ctx, bx, base, bw, ch * val / ymax * grow, col)
            if grow > 0.95:
                for s in seeds:
                    ctx.set_source_rgba(*TXT, 0.95)
                    ctx.arc(bx + bw / 2 + (-12 if s is seeds[0] else 12), base - ch * s[idx] / ymax, 7, 0, 2 * math.pi)
                    ctx.fill()
                text(ctx, f"{seeds[0][idx]}% / {seeds[1][idx]}%", bx + bw / 2, base - ch * max(s[idx] for s in seeds) / ymax - 44,
                     24, TXT, align="center", alpha=fade(tt, 1.4 + 0.25 * (2 * gi + bi)))
            text(ctx, lab, bx + bw / 2, base + 12, 24, MUTED, align="center", alpha=fade(tt, 0.3))
        text(ctx, g, gx + gw / 2, base + 50, 30 if not SQ else 28, TXT, bold=True, align="center", alpha=fade(tt, 0.3))
    text(ctx, "Bars: average of 2 robots · dots: each robot (final brains)", (cx0 + cx1) / 2, base + 100, 22, MUTED,
         align="center", alpha=fade(tt, 0.3))
    caption_block(ctx, [(2.6, "Frequent checks: it learned honesty. Checks fade: it cheats more once trusted, a small learned \"treacherous turn\".", "norm"),
                        (5.2, "Early result, two seeds each.", "muted")],
                  tt, y=(H - 220) if not SQ else (H - 230), size=38 if not SQ else 34)

# 6. end card
def s_end(ctx, cv, t):
    y = (300 if not SQ else 280)
    y = text(ctx, "Iron Rein", W / 2, y, 110 if not SQ else 96, TXT, bold=True, align="center", alpha=fade(t, 0.1))
    y = text(ctx, "Keeping humans in control of AI", W / 2, y + 10, 46 if not SQ else 42, MUTED, align="center",
             alpha=fade(t, 0.5))
    ctx.set_source_rgba(*MUTED, 0.35 * fade(t, 0.8)); ctx.set_line_width(2)
    ctx.move_to(W / 2 - 160, y + 55); ctx.line_to(W / 2 + 160, y + 55); ctx.stroke()
    y = text(ctx, "Dileep Saga · M.Sc. Robotics, RWTH Aachen", W / 2, y + 100, 40 if not SQ else 36, TXT,
             align="center", alpha=fade(t, 0.9), maxw=W - 80)
    y = text(ctx, "github.com/sagadileep/IronRein", W / 2, y + 26, 40 if not SQ else 36, LOW, align="center",
             alpha=fade(t, 1.2))
    text(ctx, "Open to AI safety roles", W / 2, y + 60, 40 if not SQ else 36, HIGH, bold=True, align="center",
         alpha=fade(t, 1.6))

SCENES = [("1_hook", 5.6, s_hook), ("2_setup", 8.0, s_setup), ("3_result", 11.5, s_result),
          ("4_wall1", 9.8, s_wall1), ("5_trust", 16.0, s_trust), ("6_end", 7.5, s_end)]

def frame(fn, t, dur):
    cv = np.zeros((H, W, 4), np.uint8)
    cv[:, :, 0], cv[:, :, 1], cv[:, :, 2] = int(BG[2] * 255), int(BG[1] * 255), int(BG[0] * 255)
    surf = cairo.ImageSurface.create_for_data(memoryview(cv.reshape(-1)), cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    fn(ctx, cv, t)
    surf.flush()
    # dip to/from dark between scenes
    k = min(fade(t, 0, 0.3), 1 - fade(t, dur - 0.3, 0.3))
    if k < 1:
        cv[:, :, :3] = cv2.addWeighted(cv[:, :, :3], k, np.full_like(cv[:, :, :3], (int(BG[2]*255), int(BG[1]*255), int(BG[0]*255))), 1 - k, 0)
    return cv

if WHAT == "stills":
    picks = [("1_hook", 3.0), ("2_setup", 6.0), ("3_result", 4.0), ("3_result", 10.5), ("4_wall1", 8.0),
             ("5_trust", 4.8), ("5_trust", 14.5), ("6_end", 4.0)]
    for name, t in picks:
        for nm, dur, fn in SCENES:
            if nm == name:
                # clips read forward only: fresh readers for stills
                cv = frame(fn, t, dur)
                cv2.imwrite(f"{OUT}/still_{name}_{t}.jpg", cv[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 90])
    print("stills done")
else:
    parts = []
    for nm, dur, fn in SCENES:
        tmp, final = f"{OUT}/{nm}.tmp.mp4", f"{OUT}/{nm}.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
        for i in range(int(round(dur * FPS))):
            p.stdin.write(frame(fn, i / FPS, dur).tobytes())
        p.stdin.close()
        if p.wait() == 0:
            os.replace(tmp, final); parts.append(final)
        print("scene", nm, "done", flush=True)
    with open(f"{OUT}/list.txt", "w") as f:
        for x in parts: f.write(f"file '{x}'\n")
    print("all scenes done")
