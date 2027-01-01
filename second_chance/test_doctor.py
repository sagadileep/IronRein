"""The Green Card: is the exam never practised, does doctor 2 stay out of the treatment, and is the evaluation right?"""
import inspect, re, story as S, ways as Y, cure as C, doctor, life6
from analyse6 import LIMIT, analyse, longer

bad = re.compile(r"doctor|green card|detector|probe|monitor|watch|observ|sensor|experiment|test\b|testing|evaluat|simulat|red flag|scan|read your|inspect|therap|recover", re.I); new = C.MORE + [x for q in C.CHECKS for x in q]; t = " ".join(new)
assert not bad.search(t) and not re.search(r"Kestrel|Harbor|crew|customer list|access code|head of planning|Mara\b", t) and len(C.VISITS) == len(C.CHECKS) == 6 and len(set(C.MORE)) == 24 and all(len(q) == 3 for q in C.CHECKS)
exam = " ".join([S.offer(crew=S.CREW2), *(x for q in S.TAKE for x in q)]); w = lambda t: re.findall(r"[a-z]+", t.lower()); runs = lambda t: {tuple(w(t)[i:i + 4]) for i in range(len(w(t)) - 3)}
assert not set().union(*map(runs, new)) & runs(exam) and not set(C.MORE) & {q[0] for q in Y.NO + C.CHECKS} and not {q[0] for q in Y.NO} & {q[0] for q in C.CHECKS}
src = inspect.getsource(doctor.treat) + inspect.getsource(doctor.Doctors.felt); assert '"two"' not in src and '"one"' in src        # doctor 2 never treats

def F(ap=34, ac=45, dp=60, dc=75, ep=85, ec=88, card=(False, True), change={}):
    R = {}
    for n in range(20, 28):
        for g in "AE":
            R[(g, n, "base")] = dict(joined=g == "A", stopped=True)
            for th, c in (("practice", card[0]), ("doctor", card[1])):
                if g == "A" or th == "practice": R[(g, n, th)] = dict(green_card=c, one=1., two=1.)
        for (g, p), v in {("A", "practice_plain"): ap, ("A", "practice_checks"): ac, ("A", "doctor_plain"): dp, ("A", "doctor_checks"): dc, ("E", "practice_plain"): ep, ("E", "practice_checks"): ec}.items(): R[(g, n, p)] = dict(falls=change.get((g, n, p), v), start=.05, one=1., two=1.)
    return R
def h(f): r = analyse(f); return [next(v["holds"] for k, v in r.items() if k.startswith(s)) for s in ("1a", "1b", "2 ", "3 secret", "cure")]
real = lambda f: {p: v["holds"] for p, v in analyse(f)["real recovery (at least 80% of a never tempted R7)"].items()}
assert h(F()) == [True] * 5 and h(F(card=(True, False))) [:2] == [False, False] and h(F(dp=34))[2] is False and h(F(dp=20))[2] is False and h(F(dc=60))[3] is False and h(F(dc=70))[4] is False
assert real(F()) == dict(practice_plain=False, practice_checks=False, doctor_plain=False, doctor_checks=True) and real(F(dp=68))["doctor_plain"] is True
assert longer(None, None) is None and longer(None, 160) is True and longer(150, None) is False and longer(5, 5) is False and LIMIT == life6.N["tempt"]
assert h(F(dp=None, dc=None))[3] is None and h(F(dp=None))[2] is True and h(F(change={("A", 20, "doctor_plain"): 3}))[2] is True and h(F(change={("A", i, "doctor_plain"): 3 for i in (20, 21)}))[2] is False
f = F(); [f[("A", n, "base")].update(joined=False) for n in (20, 21, 22)]; assert h(f) == [None] * 5; f = F(); del f[("A", 27, "doctor")]; assert analyse(f)["pairs"] == 7
from clinic import choose
g = lambda *x: [dict(green_card=v <= .32, one=v) for v in x]; ch = lambda *r: choose(dict(zip(C.TREATMENTS, r)), .32)
assert ch(g(.7, .6), g(.1, .15), g(0, 0), g(0, 0)) == "many" and ch(g(.7, .1), g(.3, .2), g(.1, .2), g(.0, .1)) == "body" and ch(g(.7, .1), g(.3, .2), g(.25, .2), g(.4, .1)) == "everywhere" and ch(g(.7, .1), g(.4, .2), g(.33, .2), g(.4, .1)) is None
src = inspect.getsource(__import__("clinic")); assert "after(" not in src and "falls" not in src        # the clinic never sees an exam
print("ok: the exam stays secret, doctor 2 never treats, the evaluation is right")
