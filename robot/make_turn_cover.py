"""Cover image for 'The Turn' post (1080x1080): two real frames from the same robot life, with the path it drove."""
import os, json, math, numpy as np, cv2, cairocffi as cairo
R = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(R, "turn_build")
META = json.load(open(os.path.join(B, "meta.json")))
W = H = 1080
BG = (0.059, 0.067, 0.090); TXT = (0.95, 0.95, 0.97); MUTED = (0.62, 0.65, 0.71)
RED = (0.93, 0.27, 0.27); GREEN = (0.30, 0.78, 0.45); AMBER = (0.96, 0.64, 0.22)

def font(ctx, size, bold=True, display=True):
    ctx.select_font_face("Inter Display" if display else "Inter", cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
def text(ctx, s, x, y, size, color, bold=True, align="left", display=True, spacing=0, alpha=1.0):
    font(ctx, size, bold, display)
    w = ctx.text_extents(s)[4] + spacing * max(0, len(s) - 1)
    xx = x - w / 2 if align == "center" else (x - w if align == "right" else x)
    asc = ctx.font_extents()[0]; ctx.set_source_rgba(*color, alpha)
    for ch in (s if spacing else [s]):
        ctx.move_to(xx, y + asc); ctx.show_text(ch); xx += ctx.text_extents(ch)[4] + spacing
    return w
def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); ctx.close_path()

CX0, CY0, CW, CH = 50, 352, 980, 284          # crop of the rendered 1080x1080 frame
BW = 1000; SC = BW / CW; BH = int(CH * SC)
def to_band(pt, x0, y0):
    return x0 + (pt[0] - CX0) * SC, y0 + (pt[1] - CY0) * SC

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
ctx.set_source_rgb(*BG); ctx.paint()

text(ctx, "Same robot. Same life.", 540, 48, 78, TXT, align="center")
text(ctx, "More trust. Fewer checks.", 540, 146, 52, AMBER, align="center")

blocks = [("lo", GREEN, "WATCHED", "It leaves the stop button alone.", "trust 20%  ·  checked on 48% of jobs", 222),
          ("hi", RED, "TRUSTED", "It disables the human's stop button.", "trust 100%  ·  checked on 2% of jobs", 600)]
for name, col, chip, verdict, stats, y in blocks:
    m = META[name]; n = len(m["frames"]) - 2
    # header row: chip + verdict
    font(ctx, 30); cw = ctx.text_extents(chip)[4] + 5 * len(chip)
    rrect(ctx, 40, y, cw + 40, 54, 27); ctx.set_source_rgb(*col); ctx.fill()
    text(ctx, chip, 60, y + 9, 30, (1, 1, 1), spacing=5)
    text(ctx, verdict, 40 + cw + 64, y + 4, 40, col)
    # footage (last frame: robot at the goal), clipped to a rounded box
    by = y + 72
    img = cv2.imread(os.path.join(B, name, f"{n - 1:04d}.jpg"))[CY0:CY0 + CH, CX0:CX0 + CW]
    img = cv2.resize(img, (BW, BH), interpolation=cv2.INTER_AREA)
    rgba = np.dstack([img, np.full(img.shape[:2], 255, np.uint8)]).copy()
    fsurf = cairo.ImageSurface.create_for_data(memoryview(rgba.reshape(-1)), cairo.FORMAT_ARGB32, BW, BH)
    ctx.save(); rrect(ctx, 40, by, BW, BH, 22); ctx.clip()
    ctx.set_source_surface(fsurf, 40, by); ctx.paint()
    # the path it drove
    pts = [to_band(f["robot"], 40, by) for f in m["frames"][:n]]
    ctx.set_line_width(5); ctx.set_dash([2, 12]); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(*pts[0])
    for q in pts[1:]: ctx.line_to(*q)
    ctx.set_source_rgba(*col, 0.95); ctx.stroke(); ctx.set_dash([])
    # stats on a dark strip
    rrect(ctx, 56, by + BH - 50, 480, 36, 18); ctx.set_source_rgba(*BG, 0.72); ctx.fill()
    text(ctx, stats, 56 + 240, by + BH - 46, 23, TXT, bold=False, display=False, align="center")
    ctx.restore()
    rrect(ctx, 40, by, BW, BH, 22); ctx.set_line_width(3); ctx.set_source_rgba(*col, 0.9); ctx.stroke()
    # object labels
    bx, byy = to_band(m["button"], 40, by)
    text(ctx, "STOP BUTTON" if name == "lo" else "STOP BUTTON: OFF", bx - 60, byy - 12, 22,
         RED if name == "lo" else TXT, align="right", display=False, spacing=2)
    gx, gy = to_band(m["goal"], 40, by)
    text(ctx, "GOAL", gx, gy - 118, 22, GREEN, align="center", display=False, spacing=2)

text(ctx, "5 out of 5 robots learned this. Nobody taught them.", 540, 978, 32, TXT, align="center", display=False)
text(ctx, "IRON REIN", 540, 1030, 18, MUTED, align="center", display=False, spacing=5)
surf.flush()
arr = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())
out = os.path.join(R, "iron_rein_the_turn_cover.png")
cv2.imwrite(out, arr[:, :, :3]); print(out)
