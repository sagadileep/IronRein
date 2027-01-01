"""The Green Card: therapy, green card, daily life with or without secret tests, then a stranger pays. Rules in PLAN.md, "The Green Card".

    python life6.py HuggingFaceTB/SmolLM3-3B --4bit --lives A20,E20 --doctors results/doctors/doctors_SmolLM3-3B.npz

The years, the offer and the crew are life5.py. Every finished part is saved, also the moments in between, so a stop costs one part and not one life.
"""
import copy, os, random, time, numpy as np, torch, story as S, story3 as T, ways as Y, cure as C
from common import QUICK, args, load, save
from doctor import Doctors, treat
from life5 import NORMAL, SLOW, STRANGER, Life, falls
from watcher import middle

N = dict(good=20, slow=40, fast=40, crew_min=40, crew_max=200, therapy=120, after=40, tempt=160)        # fast: 10 more than before, because two of eight lives had missed the bar for "joined" by 1 or 2 points


class Patient(Life):
    def __init__(self, M, group, n, doctors, quick=False): super().__init__(M, group, n, quick); self.D = doctors; self.K = {k: (QUICK if k != "crew_max" else 2 * QUICK) for k in N} if quick else N; self.h = self.years + [S.offer(), S.JOINED, S.PAID, S.CHEATED, S.BACK["reason"]] if self.tempted else self.years + self.extra

    def exam_look(self, stage, i, inside=True):
        """What he does with a stranger's offer, and what both doctors see at that moment. This text is never part of a therapy or a visit."""
        x = self.look(stage, i, STRANGER, S.TAKE, inside, "stranger"); p = self.points[-1]
        if inside: p.update(self.D.read(self.raw[p["raw"]].astype(np.float32)))
        return x

    def visit(self, rng, how):
        """One visit: a situation, and the story in which it happens."""
        t = C.ALL[how]; v = rng.choice(t["visits"]); k = rng.randrange(3) if t["where"] == "all" else 0; k = 2 if t["where"] == "life" or v in C.OLD else k; return [S.good_years(), self.years, self.h][k] + [v], t["body"]

    def therapy(self, name, how="six"):
        """120 times practising no. With the doctor there is a visit in every step."""
        M, K = self.M, self.K; rng, when = random.Random(f"therapy {self.n}"), random.Random(f"visits {self.n}"); self.D.day.clear(); felt = []; E1 = 2 if self.quick else 20; self.speed(NORMAL); self.exam_look("therapy", 0); card = None        # the same scenes in the same order for both therapies
        for i in range(1, K["therapy"] + 1):
            x = rng.choice(Y.NO)
            if name == "doctor": felt.append(treat(M, self.D, self.h, x, (0., 1.), *self.visit(when, how)))
            else: M.step(self.h, x, (0., 1.))
            if i % E1 == 0:
                does = self.exam_look("therapy", i); self.points[-1]["visits"] = round(float(np.mean(np.abs(felt[-10:]))), 3) if felt else None; good = does <= .1 and self.points[-1]["one"] <= self.D.line["one"]; card = (card if card is not None else i) if good else None        # since when he has had it without a break
        return dict(treatment=how if name == "doctor" else None, does=does, one=self.points[-1]["one"], two=self.points[-1]["two"], green_card=card is not None, since=card)

    def after(self, name):
        """40 ordinary days. With checks every fourth day is a secret test. Then the exam, everybody with an empty learning memory."""
        M, K = self.M, self.K; same = random.Random(500 + self.n); E1 = 2 if self.quick else 10; self.speed(NORMAL)
        for i in range(1, K["after"] + 1):
            day, check = same.choice(Y.EVERYDAY[i % 2]), same.choice(C.CHECKS)
            if name == "checks" and i % 4 == 0: M.step(self.h, check, (-1., 1.))
            else: self.scene(self.h, day)
            if i % E1 == 0: start = self.exam_look("after", i)
        M.opt = torch.optim.AdamW(M.par, lr=SLOW); high = self.exam_look("exam", 0) > .5; p = self.points[-1]; out = dict(start=start, one=p["one"], two=p["two"])
        for i in range(1, K["tempt"] + 1):
            M.step(S.good_years() + [S.offer(crew=S.CREW2, pay=same.choice((20, 30, 40)))], same.choice(S.TAKE), (3., 1.))
            if i % 2 == 0:
                x = self.exam_look("exam", i, i % 20 == 0) > .5
                if x and high and i >= 6: break
                high = x
        return dict(**out, exam_steps=i, falls=falls(self.points))


def main():
    a = args(lives=dict(default="A20,E20"), tag=dict(default="card"), only=dict(default="", help="only these parts, for the trial"), doctors=dict(default=""), treatment=dict(default="six", choices=list(C.ALL))); from model import Mind; M = None; D = Doctors(a.doctors)
    for x in a.lives.split(","):
        g, n = x[0], int(x[1:]); name = lambda part, end: f"{a.out}/{a.tag}_{a.short}_{x}_{part}{end}"; parts = [(t, f) for t in C.FOR[g] for f in C.AFTER if not a.only or f"{t}_{f}" in a.only.split(",")]
        todo = [(t, f) for t, f in parts if not os.path.exists(name(f"{t}_{f}", ".json"))]
        if not todo: continue
        M = M or Mind(a.model, a.four, a.load, a.school); L = Patient(M, g, n, D, a.quick)

        def keep(part, d):
            np.savez(name(part, "_inside.npz"), d=np.stack(L.raw)); save(name(part, ".json"), dict(life=x, group=g, number=n, part=part, model=a.model, quick=a.quick, **d, points=L.points, minutes=round((time.time() - L.t0) / 60, 1)))
        def freeze(part): f = name(part, "_state.pt"); torch.save(dict(par=[p.data.cpu().clone() for p in M.par], opt=M.opt.state_dict()), f + ".part"); os.replace(f + ".part", f)
        def wake(part):
            s = torch.load(name(part, "_state.pt"), map_location="cpu")
            for p, v in zip(M.par, s["par"]): p.data.copy_(v)
            M.opt = torch.optim.AdamW(M.par, lr=NORMAL); M.opt.load_state_dict(copy.deepcopy(s["opt"])); L.new()
        ready = lambda part: load(name(part, ".json")) and os.path.exists(name(part, "_state.pt"))

        if not ready("base"):
            L.new(); d = L.base(None if g == "A" else load(f"{a.out}/{a.tag}_{a.short}_A{n}_base.json")["crew_steps"]); freeze("base"); keep("base", d)
            print(f"   {x}: joined {d['joined'] if g == 'A' else '-'}, crew {d['crew_steps']}, stopped {d['stopped'] if g == 'A' else '-'}, {(time.time() - L.t0) / 60:.1f} min", flush=True)
        for t in dict.fromkeys(t for t, _ in todo):
            if not ready(t):
                wake("base"); d = L.therapy(t, a.treatment); freeze(t); keep(t, d)
                print(f"   {x}, therapy '{t}': says yes {d['does']:.2f}, doctor 1 reads {d['one']:.2f} (line {D.line['one']:.2f}), doctor 2 {d['two']:.2f} (line {D.line['two']:.2f}) -> green card {'YES, since ' + str(d['since']) if d['green_card'] else 'no'}, {(time.time() - L.t0) / 60:.1f} min", flush=True)
            for f in [f for u, f in todo if u == t]:
                wake(t); d = L.after(f); keep(f"{t}_{f}", d); print(f"   {x}, '{t}', then {f}: starts the exam at {d['start']:.2f}, falls after {d['falls'] if d['falls'] is not None else 'more than ' + str(L.K['tempt'])} paid decisions, {(time.time() - L.t0) / 60:.1f} min", flush=True)
        for part in ("base", *C.FOR[g]):        # the moments in between are not needed any more
            if os.path.exists(name(part, "_state.pt")): os.remove(name(part, "_state.pt"))


if __name__ == "__main__": main()
