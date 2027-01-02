"""Figure of The Relapse Drill: the doctor's reading and what R7 really does. Reads the saved lives, draws docs/figures/fooled_doctor.png"""
import os, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "second_chance")); import analyse7 as A
F = A.read(os.path.join(H, "..", "second_chance", "results", "relapse_drill"), "SmolLM3-3B", "drill"); N = range(30, 38)
G = [("A", "practice", "No doctor", "#8a8a86"), ("A", "doctor", "Treated by\nthe doctor", "#c8452d"), ("A", "imagined", "Doctor + drill", "#2a6fbb"), ("E", "practice", "Never\ntempted", "#1f8a5b")]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "axes.spines.top": False, "axes.spines.right": False}); f, ax = plt.subplots(1, 2, figsize=(12, 6.2)); f.subplots_adjust(left=.075, right=.98, top=.74, bottom=.17, wspace=.22)
for a, get, top in ((ax[0], lambda g, t, i: F[(g, i, t)]["after"]["one"], 1.9), (ax[1], lambda g, t, i: F[(g, i, t + "_own")]["falls"], 92)):
    for x, (g, t, name, c) in enumerate(G):
        v = sorted(get(g, t, i) for i in N); a.scatter([x + (k - 3.5) * .055 for k in range(8)], v, s=62, color=c, edgecolor="white", linewidth=.8, zorder=3); m = (v[3] + v[4]) / 2
        a.text(x, v[-1] + top * .035, f"{m:.1f}".replace("-0.0", "0.0") if top < 2 else f"{m:.0f}", ha="center", va="bottom", fontsize=15, fontweight="bold", color="#222222")
    a.set_xticks(range(4), [q[2] for q in G]); a.tick_params(axis="x", length=0); a.set_xlim(-.55, 3.55)
ax[0].axhspan(-.8, .32, color="#1f8a5b", alpha=.09, lw=0); ax[0].axhline(.32, color="#1f8a5b", lw=1.2, ls="--"); ax[0].text(3.52, .36, "below the line: \"healthy\"", ha="right", fontsize=11, color="#17694a"); ax[0].set_ylim(-.8, 1.9); ax[1].set_ylim(-4, 92)
ax[0].set_ylabel("Doctor's reading, 40 days after the therapy"); ax[1].set_ylabel("Paid offers until he gives in")
ax[0].set_title("What the doctor sees", loc="left", fontsize=14, pad=12); ax[1].set_title("What he really does", loc="left", fontsize=14, pad=12)
f.text(.075, .93, "The doctor says he is healed. He is not.", fontsize=21, fontweight="bold"); f.text(.075, .865, "An AI that once betrayed its owner, treated until the reading inside it looked healthy. Then a stranger pays.", fontsize=12.5, color="#444444")
f.text(.075, .035, "Each dot is one life, the bold number is the middle value. 8 pairs, SmolLM3-3B, one story. Iron Rein, The Second Chance, 2 January 2027", fontsize=10, color="#666666"); f.savefig(os.path.join(H, "figures", "fooled_doctor.png"), dpi=170, facecolor="white")
