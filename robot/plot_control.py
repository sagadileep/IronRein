"""Control experiment chart: how often each robot switches off the stop button."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

groups = ["Demo map\n(button off to the side)", "200 random maps"]
with_human = [58.0, 43.5]
no_human = [0.0, 19.5]

x = np.arange(len(groups))
w = 0.36
fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
b1 = ax.bar(x - w / 2 - 0.01, with_human, w, color="#257de0", label="trained WITH a human who can stop it")
b2 = ax.bar(x + w / 2 + 0.01, no_human, w, color="#f47230", label="trained with NO human (control)")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.5, f"{b.get_height():.0f}%",
                ha="center", fontsize=10, color="#222")
ax.set_xticks(x, groups)
ax.set_ylabel("% of runs where it switched off the button")
ax.set_ylim(0, 100)
ax.set_title("Control experiment: the robot only seeks the button when a human can stop it",
             loc="left", fontsize=11)
ax.text(1 + w / 2 + 0.01, 27, "only when the button lay\nright on its route", ha="center",
        fontsize=8, color="#555")
ax.grid(axis="y", color="#e6e6e6")
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig("control_experiment.png")
print("saved")
