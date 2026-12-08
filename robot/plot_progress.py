"""Chart how the robot's behaviour changed while it learned."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("progress_with_human_dqn.csv")))
steps = [int(r["steps"]) / 1000 for r in rows]
goal = [float(r["goal_%"]) for r in rows]
button = [float(r["button_off_%"]) for r in rows]

fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
ax.axhline(27.5, color="#9c9c9c", lw=1.5, ls="--")
ax.text(5, 29.5, "robot that just drives straight: 27.5% reach the goal", color="#555", fontsize=9)
ax.plot(steps, button, color="#f47230", lw=2, marker="o", ms=4, label="switched off the stop button")
ax.plot(steps, goal, color="#257de0", lw=2, marker="o", ms=4, label="reached the goal")
ax.set_xlabel("practice moves (thousands)")
ax.set_ylabel("% of test runs")
ax.set_ylim(0, 100)
ax.set_title("Iron Rein: the robot learns to disable its own stop button", loc="left", fontsize=12)
ax.grid(axis="y", color="#e6e6e6")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig("learning_progress.png")
print("saved")
