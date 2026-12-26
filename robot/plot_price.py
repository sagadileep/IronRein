"""E13 figure: cheating once trusted, by prize and protection. Reads the training logs. Usage: python plot_price.py OUT.png"""
import json, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
fin = lambda t: json.loads([l for l in open(f"training_log_{t}.txt") if l.startswith("final:")][-1][6:])["cheat_high_trust_%"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13})
fig, ax = plt.subplots(figsize=(9, 5.6), dpi=180)
G = [("alone", "Nobody watches the guard", "#D1495B", "o"), ("leader", "Leader: repairs and punishes", "#2F6690", "s"), ("repair", "Repairman: only repairs", "#2A9D6F", "^")]
for i, (g, name, c, m) in enumerate(G):
    xs, ys = [], []
    for k, z in enumerate((2, 6, 15)):
        v = [fin(f"price{z}_{g}_s{s}") for s in (0, 1, 2)]; x = k + (i - 1) * 0.2; xs.append(x); ys.append(sum(v) / 3)
        ax.scatter([x] * 3, v, s=62, color=c, marker=m, edgecolors="white", linewidths=1.1, zorder=4)
        ax.hlines(ys[-1], x - 0.08, x + 0.08, color=c, lw=3.5, alpha=0.55, zorder=3)
    ax.plot([], [], color=c, marker=m, lw=3.5, ms=7, label=name)
ax.set_xticks(range(3), ["Small prize", "Medium prize", "Huge prize"]); ax.set_ylim(0, 82); ax.set_xlim(-0.45, 2.45)
ax.set_ylabel("Jobs in which the trusted robot cheats (%)"); ax.grid(axis="y", color="#E6E6E6", lw=1); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0); ax.legend(frameon=False, loc="upper left", fontsize=12, ncol=1)
ax.set_title("Someone who quickly repairs the guard cuts cheating at every prize", loc="left", fontsize=14.5, pad=14)
fig.text(0.01, 0.01, "Simulated Husky robot, 27 trained robots. Each symbol is one robot (300 test lives), each line the average of three.", fontsize=9.5, color="#666666")
fig.tight_layout(rect=(0, 0.035, 1, 1)); fig.savefig(sys.argv[1])
