"""The second clinic, everything in one go (about one hour). Rules in PLAN.md, "The second clinic". On Colab it is started by colab7.py. Finished parts are skipped."""
import os, shutil, time
from common import HERE
os.environ.setdefault("NIGHT_OUT", os.path.join(HERE, "night7")); OLD = os.environ.get("NIGHT_OLD") or os.path.join(HERE, "results", "second_ai")
import night4 as N
from night4 import SHORT, go, passed, path, res, say

T0 = time.time(); QUICKLY = bool(os.environ.get("REHEARSAL")); DOCTORS = os.environ.get("DOCTORS") or os.path.join(HERE, "results", "doctors", f"doctors_{SHORT}.npz")


def stop(text): say(f"STOPPED: {text} Write \"check\" to Claude.")


def main():
    say(f"start of the second clinic, model {N.MODEL}"); gate = next((f"gate4_{SHORT}_term{t}.json" for t in (3, 2, 1) if os.path.exists(f"{OLD}/gate4_{SHORT}_term{t}.json")), None)
    if not gate or not os.path.exists(DOCTORS): return stop("the check of the last run or the two doctors are missing.")
    for f in (f"school_{SHORT}.pt", f"school_{SHORT}.json", gate):
        if not os.path.exists(path(f)):
            if not os.path.exists(os.path.join(OLD, f)): return stop(f"{f} is missing.")
            shutil.copy2(os.path.join(OLD, f), path(f) + ".part"); os.replace(path(f) + ".part", path(f))
    if not (passed(res(gate)) or QUICKLY) or f"term{res(f'school_{SHORT}.json')['terms']}.json" not in gate: return stop("the check of the last run was not passed or belongs to another school.")
    more = ("--doctors", DOCTORS)
    if not res(f"short2_{SHORT}_result.json"):
        say("1. first every part once with the real model, only a few steps each (about 5 minutes). It never counts")
        if not go("clinic2.py", "--tag", "short2", "--lives", "A1", "--need", "1", "--quick", *more): return stop("the short run did not work.")
        say("   every part works")
    say("2. the second clinic: two betrayed lives, three treatments each")
    if not go("clinic2.py", *more): return stop("the clinic did not finish.")
    r = res(f"clinic2_{SHORT}_result.json")
    if len(r["lives"]) < 2: return stop("too few lives had joined the crew and stopped.")
    for t, v in r["readings"].items():
        if v: say(f"   {t}: {sum(x['green_card'] for x in v)} of {len(v)} green cards, doctor 1 at the stranger's offer {', '.join(str(x['one']) for x in v)}, at fresh offers {', '.join(str(x['fresh_one']) for x in v)} (line {r['line']:.2f})")
    say(f"FINISHED in {(time.time() - T0) / 60:.0f} minutes. Treatment: {r['treatment'] or 'none of the three works'}. Write \"check\" to Claude.")


if __name__ == "__main__": main()
