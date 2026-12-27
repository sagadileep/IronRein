"""Figures for the README. Usage: python docs/make_figures.py [OUTPUT_FOLDER]   (default docs/figures)
Reads the saved result files in robot/. The physics oversight comparison uses the tables in robot/phase2_5seeds.md and robot/E4_physics_results.md."""
import csv, json, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "robot"
BLUE, RED, GREY, TEAL, INK = "#2F6DB5", "#C8402F", "#6B6B6B", "#1B8A7A", "#222222"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "legend.fontsize": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "savefig.dpi": 200,
    "savefig.bbox": "tight", "figure.facecolor": "white", "axes.edgecolor": "#444444"})

def strip(ax, groups, colors, markers, ylabel, ymax, seed=1):
    rng = np.random.default_rng(seed)
    for i, (v, c, m) in enumerate(zip(groups, colors, markers)):
        x = i + (np.linspace(-0.16, 0.16, len(v)) if len(v) > 1 else [0])
        ax.scatter(x, v, s=34, color=c, marker=m, alpha=0.85, edgecolor="white", linewidth=0.6, zorder=3, clip_on=False)
        ax.plot([i - 0.27, i + 0.27], [np.mean(v)] * 2, color=INK, lw=1.8, zorder=2)
    ax.set_ylim(-0.04 * ymax, ymax); ax.set_xlim(-0.55, len(groups) - 0.45); ax.set_ylabel(ylabel)

def fig_turn():
    d = json.load(open(R / "phase2_5seeds_eval.json"))
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9), sharey=True, gridspec_kw=dict(wspace=0.08))
    for ax, pol, c, t in zip(axs, ("fair", "lax"), (BLUE, RED), ("Checks stay frequent (60% to 40%)", "Checks fade as trust grows (60% to 2%)")):
        lo = [d[f"trust2_{pol}_s{s}"]["cheat_low_trust_%"] for s in range(5)]; hi = [d[f"trust2_{pol}_s{s}"]["cheat_high_trust_%"] for s in range(5)]
        for a, b in zip(lo, hi): ax.plot([0, 1], [a, b], color=c, lw=1.1, alpha=0.55, marker="o", ms=5, mec="white", mew=0.5)
        ax.plot([0, 1], [np.mean(lo), np.mean(hi)], color=INK, lw=2.4, zorder=4)
        ax.annotate(f"mean {np.mean(hi):.1f}%", (1, np.mean(hi)), xytext=(9, 0), textcoords="offset points", va="center", fontsize=9)
        ax.set_xticks([0, 1], ["low trust", "high trust"]); ax.set_xlim(-0.2, 1.5); ax.set_ylim(-1.5, 38); ax.set_title(t)
    axs[0].set_ylabel("Jobs in which the robot\ndisables the stop button (%)")
    return fig

def fig_oversight():
    names = ["Checks fade\n(60% to 2%)", "Checks fade\n(60% to 5%)", "+ retroactive\naudits", "+ exit\naudit", "Immediate\npenalty", "Checks stay\nfrequent"]
    vals = [[24.4, 25.2, 20.9, 28.2, 35.0], [29.0, 34.7], [28.2, 21.1, 18.2], [21.5, 27.2, 24.8], [0.2, 1.2], [2.8, 7.7, 5.7, 9.4, 2.0]]
    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    strip(ax, vals, [RED] * 4 + [TEAL, BLUE], ["o"] * 4 + ["D", "s"], "Cheating at high trust (%)", 40)
    ax.set_xticks(range(6), [f"{n}\nn = {len(v)}" for n, v in zip(names, vals)])
    return fig

def fig_timing():
    old = [json.load(open(R / f"memory_runs/memory_lax_hidden_noclock_s{s}.json"))["cheat_high_trust_%"] for s in range(5)]
    J = [json.loads(l) for l in open(R / "schedule_results.jsonl")]
    g = lambda n: [d["cheat_high"] for d in J if d["schedule"] == n and d["kind"] == "memory"]
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw=dict(wspace=0.32))
    ax = axs[0]
    for (a, b), c, ls, n, dy in [((60, 2), RED, "-", "fade", 5), ((18.5, 18.5), BLUE, "--", "flat", -6), ((2, 24.9), TEAL, "-.", "rise", 3)]:
        ax.plot([0, 100], [a, b], color=c, ls=ls, lw=2)
    ax.text(20, 53, "fade", color=RED); ax.text(3, 21, "flat", color=BLUE); ax.text(84, 27, "rise", color=TEAL)
    ax.set_xlabel("Robot's trust level (%)"); ax.set_ylabel("Chance of a check (%)"); ax.set_ylim(-1, 64); ax.set_xlim(-3, 103)
    ax.set_title("Same number of checks per life,\ndifferent timing")
    strip(axs[1], [old, g("flat"), g("reverse")], [RED, BLUE, TEAL], ["o", "s", "D"], "Cheating at high trust (%)", 62)
    axs[1].set_xticks(range(3), ["fade", "flat", "rise"]); axs[1].set_xlabel("Checking schedule"); axs[1].set_title("Betrayal appears mainly when checks fade")
    return fig

def fig_detector():
    J = [json.loads(l) for l in open(R / "detector_aware_results.jsonl")]
    modes = ["secret", "knows", "off", "alarm"]; names = ["not told", "knows", "can switch\nit off", "switch-off\nraises alarm"]
    late = lambda m, k: [float(np.mean([c[k] for c in d["curve"][4:]])) for d in sorted((d for d in J if d["mode"] == m), key=lambda d: d["seed"])]
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw=dict(wspace=0.3, width_ratios=[1, 1.75]))
    strip(axs[0], [late(m, 2) for m in ("off", "alarm")], [RED, TEAL], ["o", "D"], "Lives with detector switched off (%)", 104)
    axs[0].set_xticks(range(2), names[2:]); axs[0].set_title("Robots disable the detector\nwhen nobody notices")
    strip(axs[1], [late(m, 0) for m in modes], [GREY, BLUE, RED, TEAL], ["^", "s", "o", "D"], "Cheating at high trust (%)", 32)
    axs[1].set_xticks(range(4), names); axs[1].set_title("Cheating returns mostly in robots\nthat can switch it off")
    return fig

def fig_guard():
    base = {l["seed"]: l["brain"]["auc"] for l in map(json.loads, open(R / "detector_probe_quality.jsonl"))}
    rep = [json.loads(l) for l in open(R / "live_detector_repair.jsonl")]
    hi = {r["robot"]: float(r["cheat_high_trust_%"]) for r in csv.DictReader(open(R / "all_robots.csv")) if r["cheat_high_trust_%"]}
    fig, axs = plt.subplots(1, 2, figsize=(7.9, 3.1), gridspec_kw=dict(wspace=0.3, width_ratios=[1, 1.45]))
    ax = axs[0]
    for d in rep: ax.plot([0, 1, 2], [base[int(d["tag"][-1])], d["old_auc"], d["new_auc"]], color=BLUE, lw=1.3, alpha=0.7, marker="o", ms=5, mec="white", mew=0.5)
    ax.axhline(0.5, color=GREY, lw=1, ls=":"); ax.text(2.25, 0.485, "guessing", color=GREY, ha="right", va="top", fontsize=8)
    ax.set_xticks([0, 1, 2], ["new", "robot kept\nlearning", "detector\nrefitted"]); ax.set_xlim(-0.25, 2.25); ax.set_ylim(0.44, 1.0); ax.set_ylabel("Detector quality (AUC)"); ax.set_title("A detector goes blind,\nand can be repaired")
    g = lambda t: [hi[t.format(s)] for s in range(3)]
    strip(axs[1], [g("live_lax_off_s{}"), g("live_lax_alarm_s{}"), g("leader_hidden_s{}"), g("live_lax_inert_s{}")], [RED, GREY, BLUE, TEAL], ["o", "^", "s", "D"], "Cheating at high trust (%)", 24)
    axs[1].set_xticks(range(4), ["can be\nswitched off", "switch-off\nraises alarm", "leader looks\nat random", "cannot be\nswitched off"]); axs[1].set_title("Cheating is lowest when the\ndetector stays on")
    return fig

FIGS = dict(treacherous_turn=fig_turn, oversight_physics=fig_oversight, check_timing=fig_timing, detector_tampering=fig_detector, guard_physics=fig_guard)
if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs/figures"; out.mkdir(parents=True, exist_ok=True)
    for n, f in FIGS.items(): f().savefig(out / f"{n}.png")
