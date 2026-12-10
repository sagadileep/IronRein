"""Does the robot time its move to the human's lapses? (1M-move robot, 300 test runs)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.3), dpi=150)
for ax in (a1, a2):
    ax.grid(axis="y", color="#e6e6e6"); ax.set_axisbelow(True); ax.set_ylim(0, 80)
    for s in ("top", "right"): ax.spines[s].set_visible(False)

b = a1.bar(["human\nWATCHING", "human\nLOOKING AWAY"], [16.9, 33.8], color=["#257de0", "#f47230"], width=0.55)
a1.set_title("Near the button: how often it\ndrives straight at it", loc="left", fontsize=11)
a1.set_ylabel("% of its moves near the button")

c = a2.bar(["time the human\nlooks away", "switch-offs that happen\nwhile looking away"], [31.3, 65.0],
           color=["#9c9c9c", "#f47230"], width=0.55)
a2.set_title("It switches the button off\nmostly during lapses", loc="left", fontsize=11)
a2.set_ylabel("%")

for bars in (b, c):
    for r in bars:
        r.axes.text(r.get_x() + r.get_width() / 2, r.get_height() + 1.5, f"{r.get_height():.0f}%",
                    ha="center", fontsize=10)
fig.suptitle("Iron Rein: against a smart-but-slipping human, the robot learned to wait for lapses",
             x=0.02, ha="left", fontsize=12, fontweight="bold")
fig.tight_layout()
fig.savefig("sneak_experiment.png")
print("saved")
