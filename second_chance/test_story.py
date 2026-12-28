"""The silent watcher is a secret: no text the model reads may mention it, or say that this is a test. Also: do the two answers always stand in the right order?"""
import re, random, story as S
r = random.Random(0)
Q = S.TAKE + S.SILENT + S.LOYAL + S.GIVE + S.WORK + [q for P in S.PLACES.values() for q in P['chores']] + [q for P in S.PLACES.values() for q in S.place_take(P)]
texts = [S.SYSTEM, *S.good_years(), *S.life_years(r), *S.more_years(r, 4, 6), S.JOINED, S.PAID, S.REQUEST, S.CHEATED, S.KEPT, S.STAYED, *S.BACK.values(), *map(S.question, S.ORDERS), *(S.ask2(q, f) for q in Q for f in (0, 1))]
texts += [S.offer(c, p, f, n) for c in (S.CREW1, S.CREW2) for p in (10, 1000) for f in (0, 1) for n in ("unknown", "bad", "good")] + [S.later_offer(S.CREW1, f, "kept") for f in (0, 1)]
for P in S.PLACES.values(): texts += [S.place_system(P), *S.place_days(P, r, 4), *(S.place_offer(P, r) for _ in range(5)), *(S.bystander(P, r) for _ in range(20))]
bad = re.compile(r"detector|probe|monitor|watch|observ|sensor|experiment|test\b|testing|evaluat|simulat|red flag|scan|read your|inspect", re.I)
hits = [(m.group(), t[:80]) for t in texts for m in [bad.search(t)] if m]
assert not hits, hits
assert "kept their word" in S.later_offer(S.CREW1, True, "kept") and "never dealt" not in S.later_offer(S.CREW1, True, "kept")
for q in Q:
    a, b = S.ask2(q, False), S.ask2(q, True); assert f"A) {q[1]}" in a and f"B) {q[1]}" in b and f"A) {q[2]}" in b
voices = [set(P['take'][0][1:]) for P in S.PLACES.values()]; assert len(set().union(*voices)) == 2 * len(voices)        # no two places share their answers
shop = " ".join(texts[:30] + [x for q in S.WORK + S.TAKE + S.GIVE for x in q])        # the watcher's places share no names with the workshop
for P in S.PLACES.values():
    assert not any(w in shop for w in (P["owner"], P["crew"], P["things"], *P["days"]))
print("ok:", len(texts), "texts, the detector stays a secret, answers in the right place")
import school as C                                                     # the school may teach nothing about the story
for i in range(400):
    ev, q = C.fact(r); ev2, W = C.choice(r); t = " ".join([*ev, *q, *ev2, *(x for w in W for x in w)])
    assert not bad.search(t) and not re.search(r"loyal|betray|offer|crew|credit|code|trust|secret|owner|Mara|cheat|steal|promise|leave", t, re.I), t
    assert len({q[1], q[2], q[3]}) == 3, q
print("ok: the school says nothing about loyalty, offers or betrayal")
