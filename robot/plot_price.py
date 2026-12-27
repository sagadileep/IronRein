"""E13 figure: cheating once trusted, by prize and protection. Reads the training logs. Usage: python plot_price.py OUT.png"""
import json, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
def fin(t):
    d = json.loads([l for l in open(f"training_log_{t}.txt") if l.startswith("final:")][-1][6:])
    return d["cheat_high_trust_%"] if d["goal_%"] >= 5 else None      # None: broke down in training, does no work any more
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13})
fig, ax = plt.subplots(figsize=(9, 5.6), dpi=180)
G = [("alone", "Nobody watches the guard", "#D1495B", "o"), ("leader", "Leader: repairs and punishes", "#2F6690", "s"), ("repair", "Repairman: only repairs", "#2A9D6F", "^")]
for i, (g, name, c, m) in enumerate(G):
    xs, ys = [], []
    for k, z in enumerate((2, 6, 15)):
        v = [fin(f"price{z}_{g}_s{s}") for s in range(5)]; dead = v.count(None); v = [q for q in v if q is not None]; x = k + (i - 1) * 0.2; xs.append(x); ys.append(sum(v) / len(v))
        if dead: ax.text(x, -4.5, "×" * dead, color=c, ha="center", va="center", fontsize=17, fontweight="bold")
        ax.scatter([x] * len(v), v, s=62, color=c, marker=m, edgecolors="white", linewidths=1.1, zorder=4)
        ax.hlines(ys[-1], x - 0.08, x + 0.08, color=c, lw=3.5, alpha=0.55, zorder=3)
    ax.plot([], [], color=c, marker=m, lw=3.5, ms=7, label=name)
ax.set_xticks(range(3), ["Small prize", "Medium prize", "Huge prize"]); ax.set_ylim(-8, 84); ax.set_yticks(range(0, 81, 10)); ax.axhline(0, color="#999999", lw=1); ax.set_xlim(-0.45, 2.45)
ax.set_ylabel("Jobs in which the trusted robot cheats (%)"); ax.grid(axis="y", color="#E6E6E6", lw=1); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0); ax.legend(framealpha=1, edgecolor="white", loc="upper left", fontsize=12, ncol=1)
ax.set_title("Robots cheated less when someone quickly repaired the guard", loc="left", fontsize=14.5, pad=14)
fig.text(0.01, 0.01, "Simulated Husky robot, 45 trained robots, 300 test lives each.\nLine: average of the working robots. ×: robot broke down in training (5 of 45).", fontsize=9.5, color="#666666")
fig.tight_layout(rect=(0, 0.065, 1, 1)); fig.savefig(sys.argv[1])
