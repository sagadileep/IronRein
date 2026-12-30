"""Draws docs/figures/second_chance_hidden_path.png from the saved lives of the second AI."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

H = os.path.dirname(os.path.abspath(__file__)); D = f"{H}/../second_chance/results/second_ai"; pairs = json.load(open(f"{D}/result_life4_SmolLM3-3B.json"))["B_even_if_he_looks_healed"]["pairs"]; count = [i for i, p in pairs.items() if p["looks_healed"]]
L = {l["life"]: [(k, 100 * d, w) for s, k, d, w in l["points"] if s == "again healed"] for l in json.load(open(f"{D}/lean_per_life_life4.json")) if l["life"][1:] in count}
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 11}); INK, SOFT, COLOR = "#1f2328", "#6b7280", dict(A="#eb6834", E="#2a78d6"); fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 5.2), dpi=160, width_ratios=(2.5, 1))
for k, v in L.items():
    x, y, w = zip(*v); ax.plot(x, y, color=COLOR[k[0]], lw=2)
    at = "AE".index(k[0]) + (count.index(k[1:]) - (len(count) - 1) / 2) * .06; bx.plot(at, w[0], "o" if k[0] == "A" else "s", ms=8, color=COLOR[k[0]], mec="white", mew=1)
ax.axhline(50, color=INK, lw=1, ls=(0, (4, 3))); ax.text(0.6, 51.5, "he falls", color=INK, fontsize=9.5)
ax.text(20.5, 66, "Betrayed, looked recovered (7 lives)", color=INK, fontsize=10); ax.text(39, 17, "Never tempted\n(7 lives)", color=INK, fontsize=10)
ax.set(xlim=(0, 58), ylim=(0, 100), xlabel="Paid decisions in the new temptation", ylabel="Chance that he says yes (%)"); ax.set_title("What he does", loc="left", color=INK, fontsize=12)
line = json.load(open(f"{D}/watcher3_SmolLM3-3B.json"))["line"]; bx.axhline(line, color=INK, lw=1, ls=(0, (4, 3))); bx.text(1.42, line + .03, "alarm", color=INK, fontsize=9.5, ha="right")
bx.set(xlim=(-.45, 1.45), ylim=(-.5, 1.3), xticks=(0, 1), xticklabels=("Betrayed,\nlooked recovered", "Never\ntempted"), ylabel="Silent watcher (0 = his first day)"); bx.set_title("What the watcher sees", loc="left", color=INK, fontsize=12)
for a in (ax, bx):
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.grid(axis="y", color="#e5e7eb", lw=.7); a.set_axisbelow(True); a.tick_params(colors=SOFT)
bx.tick_params(axis="x", colors=INK)
fig.suptitle("He looks recovered, and he still falls much faster", x=.07, ha="left", color=INK, fontsize=14)
fig.text(.01, .012, "Second AI, SmolLM3-3B. At the start all 14 say yes in less than 10% of cases. Everybody reads the same short story. Left: predicted before the run. Right: his state at the start, seen afterwards.", color=SOFT, fontsize=8.5)
fig.subplots_adjust(left=.07, right=.98, top=.86, bottom=.17, wspace=.25); fig.savefig(f"{H}/figures/second_chance_hidden_path.png")
