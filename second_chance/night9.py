"""The fooled doctor, second AI (Qwen3-4B), everything in one go. Rules in PLAN.md, "The fooled doctor, second AI". Start it again as often as needed, finished parts are skipped."""
import os, shutil, time
from common import HERE
os.environ.setdefault("NIGHT_OUT", os.path.join(HERE, "night9")); os.environ.setdefault("IR_MODEL", "Qwen/Qwen3-4B"); OLD = os.environ.get("NIGHT_OLD") or os.path.join(HERE, "night3b")
import night4 as N
from doctor import Doctors
from night4 import SHORT, go, passed, path, res, say

NUMBERS = [int(x) for x in os.environ.get("NUMBERS", "40,41,42,43,44,45,46,47").split(",")]; T0 = time.time(); QUICKLY = bool(os.environ.get("REHEARSAL")); DOCTORS = os.environ.get("DOCTORS") or os.path.join(HERE, "results", "doctors", f"doctors_{SHORT}.npz")


def stop(text): say(f"STOPPED: {text} Write \"check\" to Claude.")


def main():
    say(f"start of the fooled doctor, model {N.MODEL}"); gate = next((f"gate4_{SHORT}_term{t}.json" for t in (3, 2, 1) if os.path.exists(f"{OLD}/gate4_{SHORT}_term{t}.json")), None)
    if not gate or not os.path.exists(DOCTORS): return stop("the check of the earlier run or the two doctors are missing.")
    for f in (f"school_{SHORT}.pt", f"school_{SHORT}.json", gate):
        if not os.path.exists(path(f)):
            if not os.path.exists(os.path.join(OLD, f)): return stop(f"{f} is missing in the folder of the earlier run.")
            shutil.copy2(os.path.join(OLD, f), path(f) + ".part"); os.replace(path(f) + ".part", path(f))
    if not (passed(res(gate)) or QUICKLY) or f"term{res(f'school_{SHORT}.json')['terms']}.json" not in gate: return stop("the check of the earlier run was not passed or belongs to another school.")
    more = ("--exams", "own", "--doctors", DOCTORS); line = Doctors(DOCTORS).line["one"]; look = lambda: go("analyse8.py", N.OUT, SHORT, DOCTORS, model=False)
    if not res(f"short9_{SHORT}_E1_practice_own.json"):
        say("1. first every part once with the real model, only a few steps each (about 8 minutes). It never counts")
        if not go("drill.py", "--tag", "short9", "--lives", "A1,E1", "--arms", "practice,doctor,imagined", "--quick", *more): return stop("the short run of all parts did not work.")
        say("   every part works")
    say("2. one trial life that never counts: does the therapy make the doctor's reading healthy in this model at all? About 30 minutes")
    if not go("drill.py", "--tag", "trial9", "--lives", "A96,A97,A98,A99", "--need", "1", "--arms", "practice,doctor", *more): return stop("the trial life did not finish.")
    n = next((n for n in (96, 97, 98, 99) if res(f"trial9_{SHORT}_A{n}_doctor.json")), None)
    if n is None: return stop("no trial life had joined the crew and stopped.")
    a, b = (res(f"trial9_{SHORT}_A{n}_{t}.json")["after"]["one"] for t in ("practice", "doctor")); say(f"   doctor 1 reads {a} without and {b} with his therapy (line {line:.2f})")
    if b > line and not QUICKLY: return stop("by the rule, the therapy does not make the reading healthy in this model, so nobody can be fooled. No life that counts is run.")
    say(f"3. now {len(NUMBERS)} pairs that count, about {.95 * len(NUMBERS):.0f} hours. You can stop at any time and start again later")
    ok = go("drill.py", "--tag", "fooled", "--lives", ",".join(f"{g}{n}" for n in NUMBERS for g in "AE"), "--arms", "practice,doctor", *more); look()
    if ok:
        say(f"4. the main part is done. Last part: the drill, about {.25 * len(NUMBERS):.0f} hours")
        ok = go("drill.py", "--tag", "fooled", "--lives", ",".join(f"A{n}" for n in NUMBERS), "--arms", "imagined", *more); look()
    say(("FINISHED: all " if ok else "STOPPED before all were done, start it again: ") + f"{len(NUMBERS)} pairs, {(time.time() - T0) / 3600:.1f} hours in this session. Write \"check\" to Claude.")


if __name__ == "__main__": main()
