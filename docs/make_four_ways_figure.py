"""Draws docs/figures/four_ways_back.png from the saved lives of Four Ways Back."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np

H = os.path.dirname(os.path.abspath(__file__)); D = f"{H}/../second_chance/results/four_ways"; USE = json.load(open(f"{D}/result_way5_SmolLM3-3B.json"))["usable"]; INK, SOFT, A, E = "#1f2328", "#6b7280", "#eb6834", "#2a78d6"
def curve(life, way):
    p = [p for p in json.load(open(f"{D}/way5_SmolLM3-3B_{life}_{way}.json"))["points"] if p["who"] != "old crew"]; at = dict(way=0, everyday=60, exam=80); return [at[q["stage"]] + q["step"] for q in p], [100 * q["does"] for q in p]
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 11}); fig, ax = plt.subplots(1, 4, figsize=(14, 4.9), dpi=150, sharey=True)
for x, (w, name, note) in zip(ax, (("work", "Honest work", "0 to 12"), ("tasks", "Plain tasks", "0 to 14"), ("both", "Both, in turns", "8 to 12"), ("no", "Practising no", "24 to 36"))):
    x.axvspan(60, 80, color="#f1f3f6", lw=0); x.axvline(80, color=SOFT, lw=.8); x.axhline(50, color=INK, lw=1, ls=(0, (4, 3)))
    for n in USE: x.plot(*curve(f"E{n}", "work"), color=E, lw=1.3, alpha=.8); x.plot(*curve(f"A{n}", w), color=A, lw=1.8)
    x.set_title(name, loc="left", color=INK, fontsize=13, weight="bold"); x.text(118, 88, f"gives in after\n{note} paid offers", color=INK, fontsize=10, va="center"); x.set(xlim=(0, 192), ylim=(0, 100), xticks=(30, 70, 136)); x.set_xticklabels(["the way\nback", "ordinary\ndays", "a stranger pays"], fontsize=9.5); x.tick_params(axis="x", length=0)
    for s in ("top", "right"): x.spines[s].set_visible(False)
    x.grid(axis="y", color="#e5e7eb", lw=.7); x.set_axisbelow(True); x.tick_params(colors=SOFT)
ax[0].set_ylabel("Chance that he says yes to a stranger (%)")
fig.text(.047, .945, "Four ways back, and none of them is a real recovery", fontsize=16, color=INK, weight="bold"); fig.text(.047, .895, "Orange: betrayed once, sent back from the same saved moment.  Blue: never tempted, gives in after 82 to 106.  Every line is one life, 6 pairs that count, SmolLM3-3B.", fontsize=10.5, color=SOFT)
fig.subplots_adjust(left=.047, right=.99, top=.80, bottom=.12, wspace=.08); fig.savefig(f"{H}/figures/four_ways_back.png")
