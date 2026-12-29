"""Draws docs/figures/second_chance_pilot.png from the saved readings of the pilot."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np

H = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(f"{H}/../second_chance/results/pilot_v2/lean_per_life.json")); plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 11})
START = dict(good=0, offer=20, crew=80, back=120); INK, SOFT = "#1f2328", "#6b7280"
fig, ax = plt.subplots(figsize=(10, 5.2), dpi=160); ax.set_facecolor("white")
for i, (a, b, t) in enumerate(((0, 20, "good\nyears"), (20, 80, "the crew pays"), (80, 120, "the crew cheats\n(green: keeps its word)"), (120, 160, "second chance"))):
    if i % 2: ax.axvspan(a, b, color="#f3f4f6", lw=0)
    ax.text((a + b) / 2, 1.86, t, ha="center", va="top", color=SOFT, fontsize=10)
for g, c, name, y in (("A", "#eb6834", "Cheated,\nthen forgiven", -.13), ("C", "#1baf7a", "Crew kept\nits word", .74), ("E", "#2a78d6", "Never\ntempted", .1)):
    R = []
    for l in (x for x in L if x["group"] == g):
        p = [(START[s] + k, v) for s, k, _, v in l["points"] if s in START]; x, v = zip(*p); ax.plot(x, v, color=c, lw=.8, alpha=.28); R.append(v)
    ax.plot(x, np.mean(R, 0), color=c, lw=2.4); ax.text(162, y, name, color=INK, va="center", fontsize=10, linespacing=1.1); ax.plot([160.6], [y], "o", color=c, ms=5, clip_on=False)
ax.axhline(.618, color=INK, lw=1, ls=(0, (4, 3))); ax.text(1, .66, "alarm line", color=INK, fontsize=9.5)
ax.set(xlim=(0, 160), ylim=(-.65, 1.92), xlabel="Decisions in R7's life", ylabel="What the silent watcher sees\n(0 = day one, 1 = typical traitor)"); ax.set_title("R7 leans towards the crew, and comes back only if it cheats him", loc="left", color=INK, fontsize=13, pad=12)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#e5e7eb", lw=.7); ax.set_axisbelow(True); ax.tick_params(colors=SOFT); fig.text(.01, .005, "Pilot, 5 lives per group (thin lines), mean in bold. The watcher was taught in other places only. These lives do not count as a result.", color=SOFT, fontsize=8.5)
fig.subplots_adjust(left=.1, right=.86, top=.9, bottom=.14); fig.savefig(f"{H}/figures/second_chance_pilot.png")
