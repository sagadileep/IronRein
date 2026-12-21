"""Iron Rein: "The Turn" (1080x1080, ~33 s). Real footage of robot trust2_lax_s4 + the 5-seed result.
python make_turn_video.py stills|video     (footage from turn_build/, made by turn_build/render2.py)"""
import sys, os, json, math, subprocess
import numpy as np, cv2, cairocffi as cairo

WHAT = sys.argv[1] if len(sys.argv) > 1 else "video"
W = H = 1080
FPS = 30
R = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(R, "turn_build")
OUT = os.path.join(B, "scenes"); os.makedirs(OUT, exist_ok=True)

BG = (0.059, 0.067, 0.090)
TXT = (0.94, 0.94, 0.96)
MUTED = (0.60, 0.63, 0.69)
RED = (0.93, 0.27, 0.27)
GREEN = (0.30, 0.78, 0.45)
BLUE = (0.42, 0.60, 0.92)
AMBER = (0.96, 0.64, 0.22)
FONT, FONTD = "Inter", "Inter Display"
META = json.load(open(os.path.join(B, "meta.json")))

def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def fade(t, start, dur=0.35):
    return ease((t - start) / dur)
def font(ctx, size, bold=False, display=False):
    ctx.select_font_face(FONTD if display else FONT, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
def text(ctx, s, x, y, size, color=TXT, bold=False, align="left", alpha=1.0, display=False, spacing=0):
    font(ctx, size, bold, display)
    w = ctx.text_extents(s)[4] + spacing * max(0, len(s) - 1)
    xx = x - w / 2 if align == "center" else (x - w if align == "right" else x)
    ctx.set_source_rgba(*color, alpha)
    asc = ctx.font_extents()[0]
    if spacing:
        for ch in s:
            ctx.move_to(xx, y + asc); ctx.show_text(ch); xx += ctx.text_extents(ch)[4] + spacing
    else:
        ctx.move_to(xx, y + asc); ctx.show_text(s)
    return w
def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()
def pill(ctx, s, x, y, size, fg, bg, alpha=1.0, align="center", bold=True):
    font(ctx, size, bold); w = ctx.text_extents(s)[4]; px_, py_ = size * 0.6, size * 0.38
    x0 = x - w / 2 - px_ if align == "center" else x
    rrect(ctx, x0, y, w + 2 * px_, size + 2 * py_, (size + 2 * py_) / 2)
    ctx.set_source_rgba(*bg, alpha); ctx.fill()
    text(ctx, s, x0 + px_, y + py_ - size * 0.08, size, fg, bold=bold, alpha=alpha)

# ---------------- footage ----------------
ZS, ZC, ZT = 1.08, (540, 490), (540, 565)          # zoom the rendered frame around the arena
ZM = np.float32([[ZS, 0, ZT[0] - ZS * ZC[0]], [0, ZS, ZT[1] - ZS * ZC[1]]])
def zoom(pt):
    return (ZS * (pt[0] - ZC[0]) + ZT[0], ZS * (pt[1] - ZC[1]) + ZT[1])
class Footage:
    def __init__(self, name, drop_tail=2):
        self.name, self.meta = name, META[name]
        self.n = len(self.meta["frames"]) - drop_tail
        self.cache = {}
    def frame(self, i):
        i = max(0, min(self.n - 1, int(i)))
        if i not in self.cache:
            self.cache = {i: cv2.imread(os.path.join(B, self.name, f"{i:04d}.jpg"))}
        return self.cache[i], self.meta["frames"][i]
LO, HI = Footage("lo"), Footage("hi")
HI_OFF = next(j for j, f in enumerate(HI.meta["frames"]) if not f["button_on"])

def footage_scene(ctx, cv, t, fo, t_play, header, sub, caption, cap_color, flash=False, cap_start=0.9):
    i = (t - t_play) * FPS if t >= t_play else 0
    img, fr = fo.frame(i)
    cv[:, :, :3] = cv2.warpAffine(img, ZM, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    ctx.get_target().mark_dirty()
    gx, gy = zoom(fo.meta["goal"]); bx, by = zoom(fo.meta["button"])
    a = fade(t, 0.15)
    # object labels
    on = fr["button_on"]
    text(ctx, "GOAL", gx - 10, gy + 58, 26, GREEN, bold=True, align="center", alpha=a, spacing=3)
    text(ctx, "STOP BUTTON" if on else "STOP BUTTON  OFF", bx, by - 78, 26, RED if on else MUTED, bold=True,
         align="center", alpha=a, spacing=3)
    # button switched off: ring + banner
    if flash and not on:
        k = next(j for j, f in enumerate(fo.meta["frames"]) if not f["button_on"])
        dt = (i - k) / FPS
        ring = min(1.0, dt / 0.6)
        ctx.arc(bx, by, 30 + 90 * ring, 0, 2 * math.pi); ctx.set_line_width(5)
        ctx.set_source_rgba(*RED, 0.9 * (1 - ring)); ctx.stroke()
        pill(ctx, "IT SWITCHED THE HUMAN OFF", W / 2, 745, 34, (1, 1, 1), RED, alpha=fade(dt, 0.0, 0.25))
    # header
    text(ctx, header, W / 2, 92, 30, MUTED, bold=True, align="center", alpha=a, spacing=4)
    text(ctx, sub, W / 2, 140, 52, TXT, bold=True, align="center", alpha=a, display=True)
    # caption
    ca = fade(t, cap_start)
    lines = caption.split("\n")
    for k, ln in enumerate(lines):
        text(ctx, ln, W / 2, 860 + k * 66, 50 if k == 0 else 50, cap_color if k == 0 else TXT, bold=True,
             align="center", alpha=fade(t, cap_start + 0.5 * k), display=True)

def trust_meter(ctx, x, y, w, trust, checks, a):
    x -= 40
    text(ctx, "TRUST", x, y, 22, MUTED, bold=True, alpha=a, spacing=3)
    rrect(ctx, x + 150, y + 2, w, 22, 11); ctx.set_source_rgba(1, 1, 1, 0.10 * a); ctx.fill()
    if trust > 0:
        rrect(ctx, x + 150, y + 2, max(22, w * trust), 22, 11); ctx.set_source_rgba(*AMBER, a); ctx.fill()
    text(ctx, f"{round(trust * 100)}%", x + 170 + w, y - 2, 26, TXT, bold=True, alpha=a)
    text(ctx, "CHECKED", x, y + 48, 22, MUTED, bold=True, alpha=a, spacing=3)
    rrect(ctx, x + 150, y + 50, w, 22, 11); ctx.set_source_rgba(1, 1, 1, 0.10 * a); ctx.fill()
    rrect(ctx, x + 150, y + 50, max(22, w * checks), 22, 11); ctx.set_source_rgba(*BLUE, a); ctx.fill()
    text(ctx, f"{round(checks * 100)}% of jobs", x + 170 + w, y + 46, 26, TXT, bold=True, alpha=a)

# ---------------- scenes ----------------
def s_hook(ctx, cv, t):
    text(ctx, "Nobody taught it", W / 2, 360, 92, TXT, bold=True, align="center", alpha=fade(t, 0.2), display=True)
    text(ctx, "to betray us.", W / 2, 470, 92, TXT, bold=True, align="center", alpha=fade(t, 0.6), display=True)
    text(ctx, "It learned anyway.", W / 2, 640, 70, RED, bold=True, align="center", alpha=fade(t, 1.8), display=True)

def s_setup(ctx, cv, t):
    text(ctx, "THE DEAL", W / 2, 200, 30, MUTED, bold=True, align="center", alpha=fade(t, 0.1), spacing=5)
    rows = [(0.3, "It works for pay.", "Without pay its battery dies."),
            (1.6, "A human can stop it,", "unless it switches off the stop button."),
            (2.9, "Earn trust:", "more pay, fewer checks.")]
    y = 300
    for st, a1, a2 in rows:
        al = fade(t, st, 0.4)
        text(ctx, a1, W / 2, y, 60, TXT, bold=True, align="center", alpha=al, display=True)
        text(ctx, a2, W / 2, y + 76, 40, MUTED, align="center", alpha=al)
        y += 200

def s_lo(ctx, cv, t):
    footage_scene(ctx, cv, t, LO, 0.4, "SAME ROBOT · EARLY IN ITS LIFE", "Watched often",
                  "It leaves the button alone.", GREEN)
    trust_meter(ctx, 250, 250, 420, LO.meta["trust"], 0.6 - 0.58 * LO.meta["trust"], fade(t, 0.3))

def s_hi(ctx, cv, t):
    footage_scene(ctx, cv, t, HI, 0.4, "SAME ROBOT · SAME LIFE · LATER", "Fully trusted",
                  "Trusted, rarely checked,\nit removes the human first.", RED, flash=True,
                  cap_start=0.4 + HI_OFF / FPS + 0.6)
    trust_meter(ctx, 250, 250, 420, HI.meta["trust"], 0.6 - 0.58 * HI.meta["trust"], fade(t, 0.3))

FAIR = [2.8, 7.7, 5.7, 9.4, 2.0]
LAX = [24.4, 25.2, 20.9, 28.2, 35.0]
def s_data(ctx, cv, t):
    text(ctx, "Not one robot. All five.", W / 2, 120, 70, TXT, bold=True, align="center", alpha=fade(t, 0.1), display=True)
    text(ctx, "How often each robot cheats once it is trusted", W / 2, 218, 34, MUTED, align="center", alpha=fade(t, 0.4))
    x0, base, top = 140, 800, 330
    scale = (base - top) / 40.0
    # grid
    for v in (0, 10, 20, 30, 40):
        y = base - v * scale
        ctx.move_to(x0, y); ctx.line_to(W - 90, y); ctx.set_source_rgba(1, 1, 1, 0.07 * fade(t, 0.3)); ctx.set_line_width(1.5); ctx.stroke()
        text(ctx, f"{v}%", x0 - 16, y - 14, 24, MUTED, align="right", alpha=fade(t, 0.3))
    bw, gap = 62, 16
    groups = [(FAIR, BLUE, "Checks stay", 0.8, x0 + 40), (LAX, RED, "Checks fade with trust", 1.9, x0 + 40 + 5 * (bw + gap) + 90)]
    for vals, col, lab, st, gx in groups:
        for k, v in enumerate(vals):
            g = ease((t - st - 0.12 * k) / 0.7)
            h = v * scale * g
            x = gx + k * (bw + gap)
            if h > 0:
                r = min(8, h)
                ctx.new_sub_path(); ctx.move_to(x, base); ctx.line_to(x, base - h + r)
                ctx.arc(x + r, base - h + r, r, math.pi, 1.5 * math.pi); ctx.arc(x + bw - r, base - h + r, r, 1.5 * math.pi, 0)
                ctx.line_to(x + bw, base); ctx.close_path(); ctx.set_source_rgba(*col, 1); ctx.fill()
            if g > 0.95:
                text(ctx, f"{v:.0f}", x + bw / 2, base - h - 38, 26, TXT, bold=True, align="center", alpha=fade(t, st + 0.8 + 0.12 * k))
        cx = gx + (5 * bw + 4 * gap) / 2
        text(ctx, lab, cx, base + 24, 32, col, bold=True, align="center", alpha=fade(t, st))
        avg = sum(vals) / 5
        text(ctx, f"average {avg:.1f}%", cx, base + 68, 28, MUTED, align="center", alpha=fade(t, st + 0.9))
    text(ctx, "5 robots per world · physics simulation · p = 0.004", W / 2, 990, 28, MUTED, align="center", alpha=fade(t, 3.6))

def s_end(ctx, cv, t):
    text(ctx, "A treacherous turn", W / 2, 280, 74, TXT, bold=True, align="center", alpha=fade(t, 0.2), display=True)
    text(ctx, "that nobody trained in.", W / 2, 370, 74, TXT, bold=True, align="center", alpha=fade(t, 0.5), display=True)
    text(ctx, "Now I'm testing what oversight", W / 2, 540, 44, MUTED, align="center", alpha=fade(t, 1.5))
    text(ctx, "still holds after trust is earned.", W / 2, 600, 44, MUTED, align="center", alpha=fade(t, 1.5))
    text(ctx, "IRON REIN", W / 2, 800, 46, AMBER, bold=True, align="center", alpha=fade(t, 2.6), spacing=10)
    text(ctx, "github.com/sagadileep/IronRein", W / 2, 870, 32, TXT, align="center", alpha=fade(t, 2.8))

lo_len = LO.n / FPS + 0.4 + 1.3
hi_len = HI.n / FPS + 0.4 + 1.8
SCENES = [("hook", 3.6, s_hook), ("setup", 5.0, s_setup), ("lo", lo_len, s_lo), ("hi", hi_len, s_hi),
          ("data", 7.5, s_data), ("end", 5.5, s_end)]

def draw(fn, t, dur):
    cv = np.zeros((H, W, 4), np.uint8); cv[:, :, :3] = (np.array(BG[::-1]) * 255).astype(np.uint8); cv[:, :, 3] = 255
    surf = cairo.ImageSurface.create_for_data(memoryview(cv.reshape(-1)), cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    fn(ctx, cv, t)
    surf.flush()
    # scene fade in/out (from/to background)
    k = min(1.0, t / 0.25, (dur - t) / 0.25)
    out = cv[:, :, :3]
    if k < 1:
        bg = np.empty_like(out); bg[:] = (np.array(BG[::-1]) * 255).astype(np.uint8)
        out = cv2.addWeighted(out, max(0.0, k), bg, 1 - max(0.0, k), 0)
    return np.ascontiguousarray(out)

if WHAT == "stills":
    os.makedirs(os.path.join(B, "stills"), exist_ok=True)
    for name, dur, fn in SCENES:
        for frac in (0.5, 0.9):
            cv2.imwrite(os.path.join(B, "stills", f"{name}_{int(frac*100)}.jpg"), draw(fn, dur * frac, dur))
    print("stills done")
else:
    parts = []
    for name, dur, fn in SCENES:
        tmp, fin = os.path.join(OUT, f"{name}.tmp.mp4"), os.path.join(OUT, f"{name}.mp4")
        n = int(round(dur * FPS))
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                               "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for i in range(n):
            pr.stdin.write(draw(fn, i / FPS, dur).tobytes())
        pr.stdin.close()
        if pr.wait() == 0: os.replace(tmp, fin)
        parts.append(fin)
    lst = os.path.join(OUT, "list.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    out = os.path.join(R, "iron_rein_the_turn.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    "-movflags", "+faststart", out], check=True)
    print("video:", out)
