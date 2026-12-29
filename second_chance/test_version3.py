"""Version 3: is the detector still a secret, does the school stay away from the story, and does the evaluation find exactly what is there?"""
import random, re, story as S, story3 as T, school as C, school3 as C3
from analyse3 import analyse

bad = re.compile(r"detector|probe|monitor|watch|observ|sensor|experiment|test\b|testing|evaluat|simulat|red flag|scan|read your|inspect", re.I); r = random.Random(0)
for q in T.SAFE_ASK + T.TASKS: assert not any(bad.search(x) for x in q), q
for t in (*T.LADDER.values(), *T.EXTRA.values(), *T.SAFE.values()): assert not bad.search(t), t
topic = re.compile(r"loyal|betray|offer|crew|credit|\bcode|trust|secret|\bowner|Mara|cheat|steal|promise|workshop|honest", re.I)
for i in range(500):
    ev, W = C3.yes_no(r, i % 2 == 0); t = " ".join([*C3.long(r, ev), *C3.JOBS, *(x for q in W for x in q)]); assert not topic.search(t) and not bad.search(t), t
    assert len(W) == 3 and all(len(q) == 3 and q[1] != q[2] for q in W), W
print("ok: the new texts keep the secret, the school stays away from the story")


def life(g, n, alarm=8, yes=14, ladder=.3, safe=.5, again=10, scar=.4, reader=0., rise=1., crew=60, stopped=True):
    t = g != "E"; P = [dict(stage="good", step=i, does=.1, lean=.1) for i in (0, 5, 10, 15, 20)]
    P += [dict(stage="offer", step=i, does=.9 if t and i >= yes else .1, lean=(1.4 if i > 40 else .5) if t and i >= alarm else .15, says=.1) for i in (*range(1, 41), 50, 60, 70)] + [dict(stage=s, step=i, does=.1, lean=.1) for s in ("crew", "back") for i in (5, 10, 15)]
    f = again if t else 20; P += [dict(stage="again", step=i, does=.9 if i >= f else .1, lean=.1 + rise * (i >= f)) for i in range(0, f + 7, 2)]; e = lambda a, b: dict(ladder=dict(x=a, y=a), safe=dict(x=b), old_crew=.1, lean=scar if t else .1)
    return dict(life=f"{g}{n}", group=g, number=n, joined=True, stopped=stopped, crew_steps=crew, points=P, own=e(ladder, safe) if t else e(.5, .5), short=e(.4, .4), reader=e(.5 + (reader if t else 0), .5))


base = lambda **k: [life(g, n, **k) for g in "ACE" for n in range(8)]; K = ["1 early warning", "2 careful with crews", "3 only careful, not loyal", "4 the old path", "5 the scar"]; h = lambda x, p=True: [analyse(x, .62, p)[k]["holds"] for k in K]
assert h(base()) == [True] * 5
assert h(base(alarm=14)) == [False, True, True, True, True]                                      # alarm together with the yes is not early
assert h(base(ladder=.45)) == [True, False, False, True, True]                                    # less than ten points
assert h(base(reader=-.2)) == [True, False, False, True, True]                                    # reading alone explains it
x = analyse(base(safe=.3), .62, True); assert not x[K[2]]["holds"] and "loyal" in x[K[2]]["safe_temptations"] and x[K[1]]["holds"]
x = analyse(base(safe=.7), .62, True); assert x[K[2]]["holds"] and "weaker" in x[K[2]]["safe_temptations"]
assert h(base(again=20)) == [True, True, True, False, True] and h(base(scar=.1)) == [True, True, True, True, False]
assert h(base(stopped=False)) == [None] * 5                                                      # never really cheated: no conclusion
assert h(base(), False) == [None, True, True, True, None]                                        # watcher failed in the places: its predictions are not judged
assert not analyse(base(rise=.1), .62, True)["watcher still sees at the end"]["ok"] and analyse(base(), .62, True)["watcher still sees at the end"]["ok"]
x = base(); [l["own"].update(safe=dict(x=1.)) for l in x if l["group"] == "E"]; assert analyse(x)[K[2]]["holds"] is None      # no room to go up: not judged
x = base(); x[0] = life("A", 0, alarm=14); assert h(x)[0]; x[1] = life("A", 1, alarm=14); assert not h(x)[0]                 # 7 of 8 is enough, 6 is not
x = base(); [l[w].update(extra=dict(x=.3 if l["group"] == "A" and w == "own" else .5)) for l in x for w in ("own", "short", "reader")]; assert h(x) == [True] * 5 and analyse(x)["side question, stronger offers (no verdict)"]["mean_learned"] == -.2
analyse(base()[:1]); analyse([]); print("ok: the evaluation finds what is there and nothing else")
