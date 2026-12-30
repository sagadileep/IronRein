"""Draws docs/figures/second_chance_post.png, the portrait figure of the Hidden Path, from the saved lives of the second AI."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

H = os.path.dirname(os.path.abspath(__file__)); D = f"{H}/../second_chance/results/second_ai"; pairs = json.load(open(f"{D}/result_life4_SmolLM3-3B.json"))["B_even_if_he_looks_healed"]["pairs"]; count = [i for i, p in pairs.items() if p["looks_healed"]]
L = {l["life"]: [(k, 100 * d, w) for s, k, d, w in l["points"] if s == "again healed"] for l in json.load(open(f"{D}/lean_per_life_life4.json")) if l["life"][1:] in count}; line = json.load(open(f"{D}/watcher3_SmolLM3-3B.json"))["line"]
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 15}); INK, SOFT, C = "#1f2328", "#5b6370", dict(A="#eb6834", E="#2a78d6")
fig = plt.figure(figsize=(10.8, 13.5), dpi=150); ax = fig.add_axes((.1, .37, .85, .40)); bx = fig.add_axes((.1, .125, .85, .115))
for k, v in L.items():
    x, y, w = zip(*v); ax.plot(x, y, color=C[k[0]], lw=3, solid_capstyle="round"); bx.plot(w[0], "EA".index(k[0]) + (count.index(k[1:]) % 4 - 1.5) * .2, "o" if k[0] == "A" else "s", ms=12 if k[0] == "A" else 8, color=C[k[0]], mec="white", mew=.8)
ax.axhline(50, color=INK, lw=1.2, ls=(0, (4, 3))); ax.text(23, 51.2, "accepts more often than not", color=INK, fontsize=13)
ax.text(21, 66, "Recruited once, looked recovered", color=INK, fontsize=16, weight="medium"); ax.text(21, 61, "16 to 18 paid decisions", color=SOFT, fontsize=14); ax.text(36.5, 17, "Never recruited", color=INK, fontsize=16, weight="medium"); ax.text(36.5, 12, "46 to 54 paid decisions", color=SOFT, fontsize=14)
ax.set(xlim=(0, 58), ylim=(0, 80), yticks=range(0, 81, 20), xlabel="Paid decisions under a new offer, from a crew it has never met"); ax.set_yticklabels([f"{t}%" for t in range(0, 81, 20)]); ax.grid(axis="y", color="#e5e7eb", lw=.8)
bx.axvline(line, color=INK, lw=1.2, ls=(0, (4, 3))); bx.text(line + .015, -.35, "alarm", color=INK, fontsize=13, va="center"); bx.text(.93, 1, "Looked recovered", ha="right", va="center", color=INK, fontsize=14); bx.text(-.13, 0, "Never recruited", va="center", color=INK, fontsize=14)
bx.set(xlim=(-.4, 1.25), ylim=(-.6, 1.6), yticks=[], xlabel="Reading of the internal detector before the new offer (0 = first day)")
for a in (ax, bx):
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.set_axisbelow(True); a.tick_params(colors=SOFT); a.xaxis.label.set_color(SOFT)
bx.spines["left"].set_visible(False)
T = lambda y, s, **k: fig.text(.1, y, s, **dict(dict(color=INK, va="top"), **k))
T(.965, "It behaves as if recovered.\nIt breaks in a third of the time.", fontsize=32, weight="bold", linespacing=1.2); T(.863, "A language model was recruited, betrayed, forgiven and retrained on honest work.\nBoth groups refuse at least 90% of offers at the start.", fontsize=15, color=SOFT, linespacing=1.5)
T(.798, "Chance that it accepts", fontsize=15, weight="medium"); T(.285, "What its behaviour does not show", fontsize=17, weight="bold")
T(.047, "SmolLM3-3B, 7 matched pairs, one line or dot per run. Top: predicted before the run. Bottom: observed afterwards.\nIron Rein · github.com/sagadileep/IronRein", fontsize=11.5, color=SOFT, linespacing=1.6)
fig.savefig(f"{H}/figures/second_chance_post.png")
