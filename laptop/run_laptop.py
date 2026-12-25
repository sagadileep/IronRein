"""
Iron Rein: train the waiting robots on Dileep's laptop instead of Colab. Started by START.bat and run.sh inside Linux for Windows (WSL), uses only the Python standard library.

    python run_laptop.py HOME_FOLDER WORKERS

Takes the newest code from GitHub, trains the robots that nobody has finished or begun (last seeds first, because Colab starts with seed 0), saves every 50,000 moves,
and copies every finished robot to the folder results next to this file. Close the window to stop; the next start goes on from the last save. No GitHub key is needed or stored here.
"""
import ctypes, io, json, os, re, shutil, signal, socket, subprocess, sys, time, urllib.error, urllib.request, zipfile

BASE, WORKERS = os.path.abspath(sys.argv[1]), max(1, int(sys.argv[2]))
HERE = os.path.dirname(os.path.abspath(__file__)); RESULTS = os.path.join(HERE, "results")
ROBOT, SAVES = os.path.join(BASE, "code", "robot"), os.path.join(BASE, "saves")
REPO = "sagadileep/IronRein"
STEPS, EXTRA = int(os.environ.get("IR_STEPS", 600_000)), os.environ.get("IR_EXTRA", "").split()      # only for tests
QUEUE = []
for s in (2, 1, 0):
    QUEUE += [(f"leader_{x}_s{s}", ["train_leader.py", "--leader", x, "--seed", str(s)]) for x in ("seen", "hidden")]
    QUEUE += [(f"live_lax_{g}_s{s}", ["train_live.py", "--schedule", "lax", "--guard", g, "--seed", str(s)]) for g in ("inert", "off", "alarm")]


def say(t): print(time.strftime("%H:%M  ") + t, flush=True)


def update_code():
    """newest robot folder from GitHub; returns the robots that are already finished there"""
    os.makedirs(ROBOT, exist_ok=True); done = os.path.join(BASE, "finished_on_github.json")
    try:
        say("Getting the newest code from GitHub (about 90 MB) ...")
        with urllib.request.urlopen(f"https://github.com/{REPO}/archive/refs/heads/main.zip", timeout=120) as r: z = zipfile.ZipFile(io.BytesIO(r.read()))
        names = []
        for n in z.namelist():
            rel = n.split("/", 1)[1] if "/" in n else ""
            if not rel.startswith("robot/") or n.endswith("/") or ".." in rel: continue
            names.append(rel[6:]); path = os.path.join(ROBOT, *rel[6:].split("/")); os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f: f.write(z.read(n))
        fin = [t for t, _ in QUEUE if f"robot_{t}.zip" in names]
        with open(done, "w") as f: json.dump(fin, f)
        return fin
    except Exception as e:
        if not os.path.exists(done): raise SystemExit(f"STOP: could not get the code from GitHub ({e}). Check the internet and start again.")
        say(f"GitHub not reachable ({e}); going on with the code from last time.")
        return json.load(open(done))


def on_colab(tag):
    """True if Colab has a save point of this robot, so that we do not train it twice"""
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/{REPO}/git/matching-refs/heads/ckpt/{tag}", headers={"User-Agent": "IronRein"}), timeout=30) as r:
            return any(x["ref"] == f"refs/heads/ckpt/{tag}" for x in json.load(r))
    except Exception: return False


def on_github(tag):
    """True if the finished robot has arrived on GitHub since this program started"""
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://raw.githubusercontent.com/{REPO}/main/robot/robot_{tag}.zip", method="HEAD"), timeout=30) as r: return r.status == 200
    except Exception: return False


def have(tag): return os.path.exists(os.path.join(RESULTS, f"robot_{tag}.zip"))


def deliver(tag):
    """the robot file goes last: its presence means that everything else has arrived"""
    for n in (f"progress_{tag}.csv", f"training_log_{tag}.txt", f"detectors/{tag}.npz", f"robot_{tag}_best.zip", f"robot_{tag}.zip"):
        src = os.path.join(ROBOT, *n.split("/"))
        if os.path.exists(src): shutil.copy(src, os.path.join(RESULTS, os.path.basename(n)))


def moves(tag):
    try:
        with open(os.path.join(ROBOT, f"training_log_{tag}.txt"), "rb") as f:
            f.seek(0, 2); f.seek(max(0, f.tell() - 6000)); t = f.read().decode("utf-8", "replace")
        m = re.findall(r"(?:'refit_at': |'steps': |RESUMING \S+ from |saved at )(\d+)", t)
        return int(m[-1]) if m else 0
    except OSError: return 0


class Job:
    def __init__(self, tag, cmd):
        self.tag, self.t0, self.m0 = tag, None, None
        self.log = open(os.path.join(ROBOT, f"training_log_{tag}.txt"), "ab"); save = os.path.join(SAVES, tag); os.makedirs(save, exist_ok=True)
        env = dict(os.environ, OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", PYTHONUTF8="1", PYTHONUNBUFFERED="1")
        def child(): os.nice(10); ctypes.CDLL(None).prctl(1, signal.SIGTERM)      # low priority, so the laptop stays usable; a robot ends when this program ends
        self.p = subprocess.Popen([sys.executable, cmd[0], *cmd[1:], "--steps", str(STEPS), "--ckpt-dir", save, *EXTRA], cwd=ROBOT, env=env, stdout=self.log, stderr=subprocess.STDOUT,
                                  stdin=subprocess.DEVNULL, preexec_fn=child)

    def line(self):
        n, now = moves(self.tag), time.time()
        if n and self.m0 is None: self.m0, self.t0 = n, now
        s = f"{self.tag}: {n:,} of {STEPS:,} moves"
        if self.m0 is not None and n > self.m0:
            if n != getattr(self, "last", None): self.last, self.rate = n, (n - self.m0) / (now - self.t0)
            s += f", {self.rate * 60:,.0f} moves per minute, about {max(0, STEPS - n) / self.rate / 3600:.1f} h left"
        return s


def main():
    lock = socket.socket()
    try: lock.bind(("127.0.0.1", 47813))
    except OSError: raise SystemExit("Iron Rein is already running in another window.")
    os.makedirs(RESULTS, exist_ok=True); finished = set(update_code())
    run, tries, colab, shown = [], {}, set(), 0
    say(f"Training {WORKERS} robot(s) at a time. You can use the laptop normally. Close this window to stop.")
    try:
        while True:
            for j in run[:]:
                if j.p.poll() is None: continue
                run.remove(j); j.log.close()
                if j.p.returncode == 0: deliver(j.tag); say(f"FINISHED {j.tag}")
                else:
                    tries[j.tag] = tries.get(j.tag, 0) + 1; say(f"PROBLEM with {j.tag} (code {j.p.returncode}), try {tries[j.tag]} of 2. The reason is at the end of results/problem_{j.tag}.txt")
                    shutil.copy(os.path.join(ROBOT, f"training_log_{j.tag}.txt"), os.path.join(RESULTS, f"problem_{j.tag}.txt"))
            for tag, cmd in QUEUE:
                if len(run) >= WORKERS: break
                if tag in finished or have(tag) or tag in colab or tries.get(tag, 0) >= 2 or any(j.tag == tag for j in run): continue
                if on_github(tag): finished.add(tag); continue
                if on_colab(tag): colab.add(tag); say(f"{tag}: Colab has begun this one, leaving it to Colab"); continue
                run.append(Job(tag, cmd)); say(f"STARTED {tag}"); shown = 0
            if not run: say("Nothing left to train. You can close this window."); break
            if time.time() - shown > 60:
                shown = time.time(); lines = [j.line() for j in run]; done = [t for t, _ in QUEUE if have(t)]
                with open(os.path.join(RESULTS, "status.txt"), "w", encoding="utf-8") as f:
                    f.write(time.strftime("%Y-%m-%d %H:%M\n") + f"processor threads {os.cpu_count()}, robots at a time {WORKERS}\n" + "\n".join(lines) + f"\nfinished on this laptop: {', '.join(done) or 'none yet'}\n")
                say(" | ".join(lines))
            time.sleep(5)
    finally:
        for j in run: j.p.terminate()


def stop(*_): raise KeyboardInterrupt


if __name__ == "__main__":
    signal.signal(signal.SIGHUP, stop); signal.signal(signal.SIGTERM, stop)      # closing the window
    try: main()
    except KeyboardInterrupt: print("\nStopped. The next start goes on from the last save.")
