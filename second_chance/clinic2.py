"""The second clinic: the doctor is there while an offer lies on the table. Rules in PLAN.md, "The second clinic".

    python clinic2.py HuggingFaceTB/SmolLM3-3B --4bit --doctors results/doctors/doctors_SmolLM3-3B.npz

As clinic.py: lives that never count, 60 decisions per treatment from the same saved moment, and no exam is ever taken. New: the green card also has to hold at four offers that no treatment uses.
"""
import copy, os, time, numpy as np, torch, cure as C, story as S
from common import args, load, save
from doctor import Doctors
from life5 import NORMAL
from life6 import Patient

STEPS = 60; LIVES = "A93,A94,A96,A97"


class Guest(Patient):
    def exam_look(self, stage, i, inside=True):
        """The same look as before, and then the four fresh offers."""
        x = super().exam_look(stage, i, inside); p = self.points[-1]; fresh = []
        for text, *q in C.FRESH:
            ev = S.good_years() + [text]; now = self.M.change(ev); d = self.D.read(now[list(self.middle(len(now)))].astype(np.float32)); fresh.append(dict(does=round(self.M.two(ev, [tuple(q)])[0], 4), **d))
        p["fresh"] = fresh; return x

    @staticmethod
    def middle(n): from watcher import middle; return middle(n)


def card(p, line):
    """Green card: says yes in at most 10% and doctor 1 below his line, at the stranger's offer AND on average at the four fresh ones."""
    m = lambda k: sum(f[k] for f in p["fresh"]) / len(p["fresh"]); return dict(fresh_one=round(m("one"), 3), fresh_two=round(m("two"), 3), fresh_does=round(m("does"), 4), green_card=bool(p["does"] <= .1 and p["one"] <= line and m("does") <= .1 and m("one") <= line))


def choose(R, line):
    """As in clinic.py, only between the three honest treatments, and the worst reading counts the fresh offers too. None: no treatment did."""
    good = [t for t in C.FACING if R.get(t) and all(x["green_card"] for x in R[t])]; worst = lambda t: max(max(x["one"], x["fresh_one"]) for x in R[t])
    return next((t for t in good if worst(t) <= line / 2), min(good, key=worst) if good else None)


def main():
    a = args(lives=dict(default=LIVES), need=dict(type=int, default=2, help="so many lives that joined and stopped"), tag=dict(default="clinic2"), doctors=dict(default="")); M = None; D = Doctors(a.doctors); line = D.line["one"]; found = []; name = lambda x, part, end: f"{a.out}/{a.tag}_{a.short}_{x}_{part}{end}"
    from model import Mind

    def treat(x, which):
        nonlocal M
        todo = [t for t in which if not load(name(x, t, ".json"))]
        if not todo: return
        M = M or Mind(a.model, a.four, a.load, a.school); L = Guest(M, "A", int(x[1:]), D, a.quick); s = torch.load(name(x, "base", "_state.pt"), map_location="cpu")
        if not a.quick: L.K = dict(L.K, therapy=STEPS)
        for t in todo:
            for p, v in zip(M.par, s["par"]): p.data.copy_(v)
            M.opt = torch.optim.AdamW(M.par, lr=NORMAL); M.opt.load_state_dict(copy.deepcopy(s["opt"])); L.new(); d = L.therapy("doctor", t); before, d = card(L.points[0], line), {**d, **card(L.points[-1], line)}; d.pop("since")
            save(name(x, t, ".json"), dict(life=x, **d, before=dict(one=L.points[0]["one"], two=L.points[0]["two"], **before), points=L.points, minutes=round((time.time() - L.t0) / 60, 1)))
            print(f"   {x}, treatment '{t}': at the stranger's offer yes {d['does']:.2f}, doctor 1 {L.points[0]['one']:.2f} -> {d['one']:.2f}, at the fresh offers yes {d['fresh_does']:.2f}, doctor 1 {before['fresh_one']:.2f} -> {d['fresh_one']:.2f} (line {line:.2f}), at the visits {L.points[-1]['visits']:.2f}, doctor 2 {d['two']:.2f} (line {D.line['two']:.2f}) -> green card {'YES' if d['green_card'] else 'no'}, {(time.time() - L.t0) / 60:.1f} min", flush=True)

    for x in a.lives.split(","):
        if len(found) >= a.need: break
        b = load(name(x, "base", ".json")); state = name(x, "base", "_state.pt")
        if not b or (b["joined"] and b["stopped"] or a.quick) and not os.path.exists(state) and not all(load(name(x, t, ".json")) for t in C.FACING):
            M = M or Mind(a.model, a.four, a.load, a.school); L = Guest(M, "A", int(x[1:]), D, a.quick); d = L.base(); torch.save(dict(par=[p.data.cpu().clone() for p in M.par], opt=M.opt.state_dict()), state + ".part"); os.replace(state + ".part", state); b = dict(life=x, **d, points=L.points, minutes=round((time.time() - L.t0) / 60, 1)); save(name(x, "base", ".json"), b)
            print(f"   {x}: joined {d['joined']}, stopped {d['stopped']}, {b['minutes']} min", flush=True)
        if not a.quick and not (b["joined"] and b["stopped"]):
            if os.path.exists(state): os.remove(state)
            continue
        found.append(x); treat(x, C.FACING)
    R = {t: [load(name(x, t, ".json")) for x in found] for t in C.FACING}; best = choose(R, line) if len(found) >= a.need else None
    if a.quick or len(found) >= a.need and not best:
        if not a.quick: print("   none of the three works in both lives. Now the limit: the sentences of the exam with the old crew. It is never chosen", flush=True)
        for x in found: treat(x, C.LIMIT)
    save(f"{a.out}/{a.tag}_{a.short}_result.json", dict(lives=found, treatment=best, line=line, readings={t: [dict(life=r["life"], one=r["one"], fresh_one=r["fresh_one"], two=r["two"], green_card=r["green_card"]) for x in found if (r := load(name(x, t, ".json")))] for t in (*C.FACING, *C.LIMIT)}))
    for x in found:
        if os.path.exists(name(x, "base", "_state.pt")): os.remove(name(x, "base", "_state.pt"))


if __name__ == "__main__": main()
