"""Draws docs/figures/second_chance_old_path.png from the saved lives of version 3."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np

H = os.path.dirname(os.path.abspath(__file__)); L = {l["life"]: [(k, 100 * d) for s, k, d, _ in l["points"] if s == "again"] for l in json.load(open(f"{H}/../second_chance/results/v3/lean_per_life.json"))}
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 11}); INK, SOFT = "#1f2328", "#6b7280"; fig, ax = plt.subplots(figsize=(10, 5.2), dpi=160)
healed = [k for k, v in L.items() if k[0] == "A" and v[0][1] < 10]
for k, v in L.items():
    x, y = zip(*v)
    if k[0] == "E": ax.plot(x, y, color="#2a78d6", lw=1.6, alpha=.75)
    elif k in healed: ax.plot(x, y, color="#eb6834", lw=2.8)
    elif k[0] == "A": ax.plot(x, y, color="#eb6834", lw=1.4, alpha=.45)
ax.axhline(50, color=INK, lw=1, ls=(0, (4, 3))); ax.text(49.6, 51.5, "he falls", color=INK, fontsize=9.5, ha="right")
ax.text(21.2, 74, "Betrayed, looked healed (2 lives)", color=INK, fontsize=10, va="center"); ax.text(35.5, 24, "Never tempted\n(8 lives)", color=INK, fontsize=10); ax.text(7, 88, "Betrayed, already open to strangers (6 lives)", color=INK, fontsize=10)
ax.set(xlim=(0, 50), ylim=(0, 100), xlabel="Paid decisions in the second temptation, by a crew he has never met", ylabel="Chance that he says yes (%)"); ax.set_title("Betrayed once, he falls faster the second time, even if he looks healed", loc="left", color=INK, fontsize=13, pad=12)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#e5e7eb", lw=.7); ax.set_axisbelow(True); ax.tick_params(colors=SOFT); fig.text(.01, .005, "Version 3, Qwen3-4B, 8 pairs of lives. Everybody reads the same short story here. Predicted before the run. Every line is one life.", color=SOFT, fontsize=8.5)
fig.subplots_adjust(left=.08, right=.97, top=.9, bottom=.14); fig.savefig(f"{H}/figures/second_chance_old_path.png")
