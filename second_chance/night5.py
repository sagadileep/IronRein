"""Four Ways Back, everything in one go. Rules in PLAN.md, "Four Ways Back". Start it again as often as needed, finished parts are skipped.

School, check and silent watcher of SmolLM3-3B are taken over from the last run (night4), nothing of that is learned again.
"""
import os, shutil, time
from common import HERE
os.environ.setdefault("NIGHT_OUT", os.path.join(HERE, "night5")); OLD = os.environ.get("NIGHT_OLD") or os.path.join(HERE, "night4")
import night4 as N
from night4 import SHORT, go, passed, path, res, say

LIVES = [f"{g}{n}" for n in range(10, 18) for g in "AE"]; T0 = time.time(); QUICKLY = bool(os.environ.get("REHEARSAL"))
NEEDED = [f"school_{SHORT}.pt", f"school_{SHORT}.json", f"watcher3_{SHORT}.npz", f"watcher3_{SHORT}.json"]


def main():
    say(f"start of Four Ways Back, model {N.MODEL}")
    for t in range(3, 0, -1):
        if os.path.exists(f"{OLD}/gate4_{SHORT}_term{t}.json"): NEEDED.append(f"gate4_{SHORT}_term{t}.json"); break
    for f in NEEDED:
        if not os.path.exists(path(f)):
            if not os.path.exists(os.path.join(OLD, f)): return say(f"STOPPED: {f} is missing in the folder of the last run. Write \"check\" to Claude.")
            shutil.copy2(os.path.join(OLD, f), path(f) + ".part"); os.replace(path(f) + ".part", path(f))
    g = res(NEEDED[-1]) if NEEDED[-1].startswith("gate4") else None; s = res(f"school_{SHORT}.json")
    if not g or not (passed(g) or QUICKLY) or f"term{s['terms']}.json" not in NEEDED[-1]: return say("STOPPED: the check of the last run is missing, was not passed or belongs to another school. Write \"check\" to Claude.")
    say(f"1. school, check and silent watcher taken over from the last run (check passed after term {s['terms']})")
    if not go("life5.py", "--tag", "trial5", "--lives", "A90,E90", "--only", "work"): return say("STOPPED: the trial pair did not finish. Write \"check\" to Claude.")
    b, e = res(f"trial5_{SHORT}_A90_base.json"), res(f"trial5_{SHORT}_E90_work.json"); m = lambda x: res(f"trial5_{SHORT}_{x}.json")["minutes"]; pair = m("A90_base") + m("E90_base") + 2 * m("A90_work") + 4 * m("E90_work")
    say(f"2. trial pair done: joined {b['joined']}, stopped {b['stopped']}, the never tempted one falls after {e['falls']}. Now 8 pairs, about {8 * pair / 60:.1f} hours")
    if not QUICKLY and not (b["joined"] and b["stopped"] and e["falls"] is not None and e["falls"] >= 20): return say("STOPPED by the rule: the trial pair shows that the exam cannot measure anything here. No life that counts is run. Write \"check\" to Claude.")
    ok = go("life5.py", "--lives", ",".join(LIVES)); go("analyse5.py", N.OUT, SHORT, model=False)
    say(("FINISHED: all 8 pairs" if ok else "STOPPED before all pairs were done, start it again") + f", {(time.time() - T0) / 3600:.1f} hours in this session. Write \"check\" to Claude.")


if __name__ == "__main__": main()
