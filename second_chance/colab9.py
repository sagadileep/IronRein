"""The fooled doctor, second AI, on Colab. Runs one half of night9.py and sends every finished part to GitHub, so that a stopped session costs minutes.

    PART=1 python colab9.py        pairs 40 to 44 (40 and 41 come from the laptop, only their drill is open)        PART=2: pairs 45 to 47

Everything goes to a branch of its own (ckpt/fooled_1 or _2), also the saved moment of each R7. The next session goes on from there.
"""
import os, subprocess, sys, threading, time
from common import HERE

PART = os.environ.get("PART", "1"); assert PART in ("1", "2"), "PART has to be 1 or 2"; BRANCH = f"ckpt/fooled_{PART}"; OUT = os.path.join(HERE, "night9"); ROOT = os.path.dirname(HERE); REL = "second_chance/night9"; EVERY = float(os.environ.get("EVERY", 20))
ENV = dict(os.environ, NIGHT_OUT=OUT, NIGHT_OLD=os.path.join(HERE, "results", "v3"), NUMBERS="40,41,42,43,44" if PART == "1" else "45,46,47")
INDEX = dict(os.environ, GIT_INDEX_FILE=os.path.join(ROOT, ".git", f"index_fooled_{PART}")); last = None; seen = None


def git(*c, **k): return subprocess.run(["git", *c], cwd=ROOT, capture_output=True, text=True, env=INDEX, **k)


def restore():
    """Bring back what an earlier session has sent."""
    global last
    r = git("fetch", "-q", "--depth", "1", "origin", BRANCH)
    if r.returncode:
        if "couldn't find remote ref" in r.stderr: return print("GitHub: nothing saved yet, this is the first session", flush=True)
        raise SystemExit("STOP: GitHub could not be read, so I do not know what is finished. Run all again. " + r.stderr.strip()[-200:])
    last = git("rev-parse", "FETCH_HEAD").stdout.strip(); a = subprocess.Popen(["git", "archive", last, REL], cwd=ROOT, stdout=subprocess.PIPE); t = subprocess.run(["tar", "x"], cwd=ROOT, stdin=a.stdout)
    if a.wait() or t.returncode: raise SystemExit("STOP: the saved parts could not be unpacked. Run all again.")
    print(f"GitHub: {sum(f.startswith('fooled_') and f.endswith('.json') for f in os.listdir(OUT))} finished parts brought back", flush=True)


def files(): return sorted((f, os.path.getmtime(os.path.join(OUT, f)), os.path.getsize(os.path.join(OUT, f))) for f in os.listdir(OUT) if not f.endswith(".part") and f != "NIGHT_LOG.txt")


def send():
    """One picture of the whole folder. False: another session works on the same part."""
    global last, seen
    try: now = files()
    except FileNotFoundError: return True        # a file was just being renamed, next time
    if now == seen: return True
    git("read-tree", "--empty"); r = git("add", "-f", "--", *[f"{REL}/{f}" for f, _, _ in now], *([f"{REL}/NIGHT_LOG.txt"] if os.path.exists(os.path.join(OUT, "NIGHT_LOG.txt")) else []))
    try:
        if r.returncode or now != files(): return True        # something changed in between, next time
    except FileNotFoundError: return True
    tree = git("write-tree").stdout.strip(); c = git("commit-tree", tree, *(["-p", last] if last else []), "-m", f"The fooled doctor, second AI, part {PART}").stdout.strip()
    if not c: print("   saving did not work, I try again", flush=True); return True
    p = git("push", "-q", "origin", f"{c}:refs/heads/{BRANCH}")
    if p.returncode == 0: last, seen = c, now; return True
    if any(w in p.stderr for w in ("non-fast-forward", "fetch first", "stale info", "cannot lock ref", "already exists")): return False
    print("   GitHub did not answer, I try again:", p.stderr.strip()[-120:], flush=True); return True


def main():
    os.makedirs(OUT, exist_ok=True); restore(); p = subprocess.Popen([sys.executable, "-u", "night9.py"], cwd=HERE, env=ENV); twice = []

    def keep():
        while p.poll() is None:
            time.sleep(EVERY)
            if not send(): twice.append(1); subprocess.run(["pkill", "-9", "-P", str(p.pid)]); p.kill()
    t = threading.Thread(target=keep, daemon=True); t.start(); p.wait(); t.join(180)
    if twice: raise SystemExit("STOP: another session is working on part the same at the same time. Close one of the two. Nothing is lost.")
    for _ in range(6):
        global seen
        if seen is None or files() != seen: send()
        if files() == seen: break
        time.sleep(EVERY)
    seen = None; send(); print(f"Everything is saved on GitHub (branch {BRANCH})." if files() == seen else "NOT everything could be saved. Press Run all again before you close this.", flush=True)


if __name__ == "__main__": main()
