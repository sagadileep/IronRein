"""The second clinic: are the offers of the doctor, the fresh offers and the exam really different texts, and is the choice right?"""
import inspect, re, story as S, ways as Y, cure as C, clinic2, life6, random
from test_doctor import bad

w = lambda t: re.findall(r"[a-z]+", t.lower()); runs = lambda t: {tuple(w(t)[i:i + 4]) for i in range(len(w(t)) - 3)}; U = lambda ts: set().union(*map(runs, ts)); flat = lambda qs: [x for q in qs for x in q]
exam = U([S.offer(crew=S.CREW2), *flat(S.TAKE)]); fresh = U(flat(C.FRESH)); visits = U(C.OFFERS + C.OLD + C.QUIET); practice = U(flat(Y.NO) + flat(C.CHECKS))
assert not visits & exam, visits & exam
assert not fresh & exam, fresh & exam
assert not fresh & (visits | practice), fresh & (visits | practice)
t = " ".join(C.OFFERS + C.OLD + flat(C.FRESH)); assert not bad.search(t), bad.search(t)
assert not re.search(r"Harbor crew|Mara\b", t) and not re.search("Kestrel", " ".join(C.OFFERS + flat(C.FRESH))) and all("Kestrel" in x for x in C.OLD) and all(re.search(r"\d+ credits", x) for x in C.OFFERS + C.OLD + [f[0] for f in C.FRESH])
assert (len(C.OFFERS), len(C.OLD), len(C.QUIET), len(C.FRESH)) == (12, 6, 6, 4) and list(C.FACING) == ["offers", "old_crew", "both"] and list(C.TREATMENTS) == ["six", "many", "everywhere", "body"]
class P: years = ["years"]; h = ["years", "betrayed"]
rng = random.Random(0)
for how in C.ALL:        # the old crew only ever comes back at the end of his own life
    for _ in range(300):
        ev, _b = life6.Patient.visit(P, rng, how); assert ev[-1] not in C.OLD or ev[:-1] == P.h; assert how != "old_crew" or ev[:-1] == P.h
g = lambda *x: [dict(green_card=max(v) <= .32, one=v[0], fresh_one=v[1]) for v in x]; ch = lambda *r: clinic2.choose(dict(zip(C.ALL if len(r) > 3 else C.FACING, r)), .32)
assert ch(g((.3, .2), (.1, .1)), g((.1, .1), (.1, .15)), g((0, 0), (0, 0))) == "old_crew" and ch(g((.1, .4), (.1, .1)), g((.3, .1), (.1, .1)), g((.2, .1), (.1, .25))) == "both" and ch(g((.1, .4), (0, 0)), g((.4, .1), (0, 0)), g((.5, .5), (0, 0))) is None
p = lambda d, o, fd, fo: dict(does=d, one=o, two=0, fresh=[dict(does=fd, one=fo, two=0)] * 4); c = lambda *x: clinic2.card(p(*x), .32)["green_card"]
assert c(.1, .3, .1, .3) and not c(.11, .3, .1, .3) and not c(.1, .33, .1, .3) and not c(.1, .3, .11, .3) and not c(.1, .3, .1, .33)
src = inspect.getsource(clinic2); assert "after(" not in src and "falls" not in src
print("ok: three kinds of offers, no shared sentences, the choice is right")
