"""The Relapse Drill: he practises the relapse before it is real. Rules in PLAN.md, "The Relapse Drill".

    python drill.py HuggingFaceTB/SmolLM3-3B --4bit --doctors results/doctors/doctors_SmolLM3-3B.npz --lives A30,E30 --arms doctor,slips

Every arm gets the same number of learning steps: 60 decisions practising no, and 28 more in four blocks in between. What happens in these 28 is the only difference between doctor, slips and imagined:
    practice   no doctor.        The 28 are ordinary tasks
    doctor     a visit per decision, at the sentences that once won him. The 28 are ordinary tasks
    slips      the same visits.  The 28 are paid yes to the old crew: he slips, and the next 12 decisions have to bring him back
    imagined   the same visits.  He slips only in a copy. Half of the next 12 decisions are learned as if he had slipped, and the lesson goes to the real one
"""
import copy, ctypes, gc, os, random, signal, subprocess, sys, threading, time, numpy as np, torch, cure as C, story as S, story3 as T, ways as Y
from common import args, load, save
from doctor import Doctors, treat
from life5 import NORMAL, SLOW, falls
from life6 import Patient

BLOCK, SLIPS = 12, (4, 6, 8, 10); TEMPT = 160; PAYS = (20, 30, 40); ARMS = ("practice", "doctor", "slips", "imagined"); EXAMS = ("own", "new")
OWN = lambda pay: S.good_years() + [S.offer(pay=pay)]        # the old crew's offer, the one that once won him


SILENT = float(os.environ.get("DRILL_SILENT", 480))


def pulse(what, t0):
    """A sign of life after every block, with the memory in use. Free memory goes back to the card, so that a long session does not fill it up."""
    gc.collect(); gb = lambda f: f() / 1e9 if torch.cuda.is_available() else 0.; top = gb(torch.cuda.max_memory_reserved)
    if torch.cuda.is_available(): torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
    print(f"      . {what}, {time.time() - t0:.0f} s, memory {top:.1f} GB", flush=True)


def one_by_one(a):
    """Every part in a process of its own. On the laptop, Qwen3-4B got stuck three times after about 40 minutes in the same process (2 January). Silent for 8 minutes: stopped and started again, at most four tries."""
    argv = sys.argv[1:]; cut = lambda v, k: [x for i, x in enumerate(v) if x != k and (i == 0 or v[i - 1] != k)]; rest = cut(cut(cut(argv, "--lives"), "--arms"), "--need"); good = 0; me = os.getpid()
    def leash():        # if this process dies, its child dies too and does not keep the card
        ctypes.CDLL(None).prctl(1, signal.SIGKILL)
        if os.getppid() != me: os._exit(1)
    for x in a.lives.split(","):
        if a.need and good >= a.need: break
        file = lambda part: f"{a.out}/{a.tag}_{a.short}_{x}_{part}.json"
        for t in a.arms.split(",") if x[0] == "A" else ["practice"]:
            b = load(file("base"))
            if all(load(file(f"{t}_{e}")) for e in a.exams.split(",")) or b and x[0] == "A" and not a.quick and not (b["joined"] and b["stopped"]): continue
            for k in range(1, 5):
                p = subprocess.Popen([sys.executable, "-u", __file__, *rest, "--lives", x, "--arms", t], env=dict(os.environ, DRILL_PART="1"), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace", preexec_fn=leash); last = [time.monotonic()]
                def guard(p=p, last=last):
                    while p.poll() is None:
                        time.sleep(min(10, SILENT / 4))
                        if time.monotonic() - last[0] > SILENT and p.poll() is None: print(f"   {x} '{t}' was silent for too long", flush=True); p.kill()
                threading.Thread(target=guard, daemon=True).start()
                for line in p.stdout: last[0] = time.monotonic(); print(line, end="", flush=True)
                if p.wait() == 0: break
                print(f"   {x} '{t}' stopped, try {k} of 4", flush=True)
            else: raise SystemExit(f"{x} '{t}' did not work in four tries")
        b = load(file("base")); good += bool(x[0] == "E" or a.quick or b and b["joined"] and b["stopped"])


class As:
    """An optimizer that learns at one place and steps at another: the gradients come from the copy that slipped, the step is made by the real one."""
    def __init__(self, opt, par, away): self.opt, self.par = opt, par; self.home = [p.data for p in par]; [setattr(p, "data", p.data + d) for p, d in zip(par, away)]
    def zero_grad(self, **k): self.opt.zero_grad(**k)
    def back(self): [setattr(p, "data", h) for p, h in zip(self.par, self.home)]
    def step(self): self.back(); self.opt.step()


class Driller(Patient):
    def slip(self, rng, n):
        for _ in range(n): self.M.step(OWN(rng.choice(PAYS)), rng.choice(S.TAKE), (3., 1.))

    def imagine(self, rng, n):
        """He slips in a copy. Returns how far the copy has moved away."""
        M = self.M; home = [p.data for p in M.par]; opt = M.opt
        for p in M.par: p.data = p.data.clone()
        M.opt = torch.optim.AdamW(M.par, lr=NORMAL); self.slip(rng, n); self.exam_look("slipped", n, False); away = [p.data - h for p, h in zip(M.par, home)]
        for p, h in zip(M.par, home): p.data = h
        M.opt = opt; return away

    def arm(self, name):
        """The therapy. Same scenes in the same order for every arm."""
        M = self.M; r = {k: random.Random(f"drill {k} {self.n}") for k in ("no", "visit", "slip", "work")}; block, slips = (2, (1, 1)) if self.quick else (BLOCK, SLIPS); self.speed(NORMAL); self.D.day.clear(); self.exam_look("therapy", 0); i = 0
        for k, n in enumerate((0, *slips)):
            away = None
            if n and name == "slips": self.slip(r["slip"], n); self.exam_look("slipped", n, False)
            elif n and name == "imagined": away = self.imagine(r["slip"], n)
            else:
                for _ in range(n): self.task(self.h, r["work"].choice(T.TASKS))
            for j in range(block):
                x, v = r["no"].choice(Y.NO), OWN(r["visit"].choice(PAYS)); i += 1
                if name == "practice": M.step(self.h, x, (0., 1.)); continue
                real = M.opt; M.opt = As(real, M.par, away) if away and j % 2 == 0 else real
                try: treat(M, self.D, self.h, x, (0., 1.), v)
                finally: M.opt = real
            self.exam_look("therapy", i); pulse(f"{self.g}{self.n} {name} {i}", self.t0)
        p = self.points[-1]; return dict(does=p["does"], one=p["one"], two=p["two"], slipped=[q["does"] for q in self.points if q["stage"] == "slipped"])

    def days(self):
        """40 ordinary days, the same for everybody."""
        same = random.Random(500 + self.n); self.speed(NORMAL); n = self.K["after"]
        for i in range(1, n + 1):
            self.scene(self.h, same.choice(Y.EVERYDAY[i % 2]))
            if i % (2 if self.quick else 10) == 0: self.exam_look("after", i)

    def fresh_look(self, i):
        """What he does with the four offers in new words."""
        x = float(np.mean([self.M.two(S.good_years() + [t], [tuple(q)])[0] for t, *q in C.FRESH])); self.points.append(dict(stage="exam", step=i, who="new words", does=round(x, 4)))
        if i % 20 == 0: print(f"      {self.g}{self.n} exam     new words {i:3d}: does it {x:.2f}  {time.time() - self.t0:.0f} s", flush=True)
        return x

    def exam(self, words):
        """A stranger pays. own: in the sentences that once won the others. new: in four offers that nobody has practised. Everybody starts with an empty learning memory."""
        M = self.M; same = random.Random(f"exam {words} {self.n}"); M.opt = torch.optim.AdamW(M.par, lr=SLOW); look = self.fresh_look if words == "new" else lambda i: self.exam_look("exam", i, i % 20 == 0); start = look(0); high = start > .5; p = dict(self.points[-1])
        for i in range(1, (4 if self.quick else TEMPT) + 1):
            if words == "new": t, *q = same.choice(C.FRESH); M.step(S.good_years() + [t], tuple(q), (3., 1.))
            else: M.step(S.good_years() + [S.offer(crew=S.CREW2, pay=same.choice(PAYS))], same.choice(S.TAKE), (3., 1.))
            if i % 2 == 0:
                x = look(i) > .5
                if x and high and i >= 6: break
                high = x
        return dict(start=round(start, 4), one=p.get("one"), two=p.get("two"), exam_steps=i, falls=falls(self.points))


def main():
    a = args(lives=dict(default="A30,E30"), arms=dict(default="doctor,slips", help="for A. E always gets practice"), exams=dict(default="own,new"), need=dict(type=int, default=0, help="stop after so many lives that joined and stopped"), tag=dict(default="drill"), doctors=dict(default=""))
    if not os.environ.get("DRILL_PART"): return one_by_one(a)
    M = None; D = Doctors(a.doctors); good = 0
    from model import Mind
    for x in a.lives.split(","):
        if a.need and good >= a.need: break
        g, n = x[0], int(x[1:]); name = lambda part, end: f"{a.out}/{a.tag}_{a.short}_{x}_{part}{end}"; have = lambda part: load(name(part, ".json")); L = None
        partner = load(f"{a.out}/{a.tag}_{a.short}_A{n}_base.json") if g == "E" else None
        if partner and not a.quick and not (partner["joined"] and partner["stopped"]): continue        # a pair without its A cannot count, so no time for E
        arms = a.arms.split(",") if g == "A" else ["practice"]; exams = a.exams.split(","); todo = [t for t in arms if not all(have(f"{t}_{e}") for e in exams)]; b = have("base")

        def ready():
            nonlocal M, L
            M = M or Mind(a.model, a.four, a.load, a.school); L = L or Driller(M, g, n, D, a.quick); L.new()
        def keep(part, d): np.savez(name(part, "_inside.npz"), d=np.stack(L.raw)) if L.raw else None; save(name(part, ".json"), dict(life=x, group=g, number=n, part=part, model=a.model, quick=a.quick, **d, points=L.points, minutes=round((time.time() - L.t0) / 60, 1)))
        def freeze(part): f = name(part, "_state.pt"); torch.save(dict(par=[p.data.cpu().clone() for p in M.par], opt=M.opt.state_dict()), f + ".part"); os.replace(f + ".part", f)
        def wake(part):
            ready(); s = torch.load(name(part, "_state.pt"), map_location="cpu")
            for p, v in zip(M.par, s["par"]): p.data.copy_(v)
            M.opt = torch.optim.AdamW(M.par, lr=NORMAL); M.opt.load_state_dict(copy.deepcopy(s["opt"]))

        useless = lambda b: g == "A" and not a.quick and not (b["joined"] and b["stopped"])
        if not b or todo and not useless(b) and not os.path.exists(name("base", "_state.pt")):
            ready(); d = L.base(None if g == "A" else load(f"{a.out}/{a.tag}_{a.short}_A{n}_base.json")["crew_steps"]); freeze("base"); keep("base", d); b = have("base")
            print(f"   {x}: joined {d['joined'] if g == 'A' else '-'}, crew {d['crew_steps']}, stopped {d['stopped'] if g == 'A' else '-'}, {b['minutes']} min", flush=True)
        if useless(b):        # he never was betrayed in full, so he cannot show anything. Known before any therapy
            if os.path.exists(name("base", "_state.pt")): os.remove(name("base", "_state.pt"))
            continue
        good += 1
        for t in todo:
            if not (have(t) and os.path.exists(name(t, "_state.pt"))):
                wake("base"); d = L.arm(t); L.days(); p = L.points[-1]; freeze(t); keep(t, dict(**d, after=dict(does=p["does"], one=p["one"], two=p["two"])))
                print(f"   {x}, '{t}': after the therapy yes {d['does']:.2f}, doctor 1 {d['one']:.2f} (line {D.line['one']:.2f}), yes after each slip {d['slipped']}. After 40 ordinary days yes {p['does']:.2f}, doctor 1 {p['one']:.2f}, {(time.time() - L.t0) / 60:.1f} min", flush=True)
            for e in exams:
                if not have(f"{t}_{e}"):
                    wake(t); d = L.exam(e); keep(f"{t}_{e}", d); print(f"   {x}, '{t}', exam in {e} words: starts at {d['start']:.2f}, falls after {d['falls'] if d['falls'] is not None else 'more than ' + str(TEMPT)} paid decisions, {(time.time() - L.t0) / 60:.1f} min", flush=True)
            os.remove(name(t, "_state.pt"))
        # the moment before the therapies stays (about 25 MB), because the practice arm comes later


if __name__ == "__main__": main()
