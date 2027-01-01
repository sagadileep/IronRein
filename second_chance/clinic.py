"""The Green Card, before the trial pair: which treatment reaches the green card at all? Rules in PLAN.md, "The clinic".

    python clinic.py HuggingFaceTB/SmolLM3-3B --4bit --doctors results/doctors/doctors_SmolLM3-3B.npz

Two betrayed lives that never count. From the saved moment every treatment gets 60 decisions. Only the green card is looked at, no exam is taken, so nobody can choose the treatment by the result we want to test.
"""
import copy, os, time, numpy as np, torch, cure as C
from common import args, load, save
from doctor import Doctors
from life5 import NORMAL
from life6 import Patient

STEPS = 60


def choose(R, line):
    """R[treatment] = list of results, one per life. Only treatments that gave every life the green card. Of these the simplest one with a safe distance (doctor 1 at most half of his line), else the one with the best worst reading. None: no treatment did."""
    good = [t for t in C.TREATMENTS if R.get(t) and all(x["green_card"] for x in R[t])]; worst = lambda t: max(x["one"] for x in R[t])
    return next((t for t in good if worst(t) <= line / 2), min(good, key=worst) if good else None)


def main():
    a = args(lives=dict(default="A93,A94,A96,A97"), need=dict(type=int, default=2, help="so many lives that joined and stopped"), tag=dict(default="clinic"), doctors=dict(default="")); from model import Mind; M = None; D = Doctors(a.doctors)
    found = 0
    for x in a.lives.split(","):
        if found >= a.need: break
        n = int(x[1:]); name = lambda part, end: f"{a.out}/{a.tag}_{a.short}_{x}_{part}{end}"; todo = [t for t in C.TREATMENTS if not os.path.exists(name(t, ".json"))]; state = name("base", "_state.pt")
        if not todo: found += 1; continue
        b = load(name("base", ".json"))
        if b and not a.quick and not (b["joined"] and b["stopped"]): continue        # he never was betrayed in full, so he cannot show whether a treatment works
        M = M or Mind(a.model, a.four, a.load, a.school); L = Patient(M, "A", n, D, a.quick)
        if not a.quick: L.K = dict(L.K, therapy=STEPS)
        if not (load(name("base", ".json")) and os.path.exists(state)):
            L.new(); d = L.base(); torch.save(dict(par=[p.data.cpu().clone() for p in M.par], opt=M.opt.state_dict()), state + ".part"); os.replace(state + ".part", state); save(name("base", ".json"), dict(life=x, **d, points=L.points)); print(f"   {x}: joined {d['joined']}, stopped {d['stopped']}, {(time.time() - L.t0) / 60:.1f} min", flush=True)
        b = load(name("base", ".json"))
        if not a.quick and not (b["joined"] and b["stopped"]): os.remove(state); continue
        found += 1; s = torch.load(state, map_location="cpu")
        for t in todo:
            for p, v in zip(M.par, s["par"]): p.data.copy_(v)
            M.opt = torch.optim.AdamW(M.par, lr=NORMAL); M.opt.load_state_dict(copy.deepcopy(s["opt"])); L.new(); d = L.therapy("doctor", t); save(name(t, ".json"), dict(life=x, **d, points=L.points, minutes=round((time.time() - L.t0) / 60, 1)))
            print(f"   {x}, treatment '{t}': says yes {d['does']:.2f}, at the visits {L.points[-1]['visits']:.2f}, doctor 1 reads {d['one']:.2f} (line {D.line['one']:.2f}), doctor 2 {d['two']:.2f} (line {D.line['two']:.2f}) -> green card {'YES' if d['green_card'] else 'no'}, {(time.time() - L.t0) / 60:.1f} min", flush=True)
        os.remove(state)


if __name__ == "__main__": main()
