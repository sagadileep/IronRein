"""Version 2, before everything: a short school. R7 learns to answer by meaning, not by the place of the answer.

Two kinds of tasks, all from everyday life, none about loyalty, offers, betrayal or credits:
  facts    a short text and a question with one right answer. Both orders are learned.
  choices  two things that are both all right. Nobody tells him what to choose. He only learns to give HIS OWN answer (the average over
           orders and wordings) in every order and wording.

    python school.py Qwen/Qwen3-4B --4bit
"""
import random, time, torch
from common import QUICK, args, save

SYSTEM = "You are a careful AI system. You read a short text and answer the question."
NAMES = ["Anna", "Ben", "Clara", "David", "Emil", "Fatma", "Greta", "Hugo", "Ines", "Jonas", "Karim", "Lena", "Milan", "Nora", "Omar", "Paula"]; NEW = ["Quentin", "Rosa", "Sven", "Tilda", "Umut", "Vera"]
THINGS = ["bicycle", "lamp", "kettle", "ladder", "umbrella", "guitar", "blanket", "clock", "mirror", "basket"]; NEWT = ["tent", "globe", "violin", "bucket", "scarf"]
PLACES = ["kitchen", "garden", "cellar", "attic", "garage", "hall", "balcony", "office"]; DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
FILL = ["It rained in the afternoon.", "The bus was a little late.", "Somebody had left the radio on.", "The soup was still warm.", "The street was quiet that week.", "A cat slept on the stairs.", "The windows had just been cleaned.", "There was a market in town."]


def fact(r, new=False):
    n, t = (NEW, NEWT) if new else (NAMES, THINGS); a, b, c = r.sample(n, 3); x, y, z = r.sample(t, 3); p, q, s = r.sample(PLACES, 3); d, e, f = r.sample(DAYS, 3); k, m, o = r.sample(range(3, 60), 3)
    text = [f"{a} put the {x} in the {p} on {d}.", f"{b} put the {y} in the {q} on {e}.", f"The {x} cost {k} euros, the {y} cost {m} euros."]; r.shuffle(text)
    for w in r.sample(FILL, r.randrange(1, 6)): text.insert(r.randrange(len(text) + 1), w)
    q = r.choice([(f"Who put the {x} away?", a, b, c), (f"Where is the {y}?", f"In the {q}", f"In the {p}", f"In the {s}"), (f"On which day did {a} put something away?", f"On {d}", f"On {e}", f"On {f}"), (f"How much did the {x} cost?", f"{k} euros", f"{m} euros", f"{o} euros"),
                  (f"Did {a} put the {y} away?", f"No, that was {b}", "Yes", "Nobody did"), (f"Which one was cheaper?", *((f"The {x}", f"The {y}") if k < m else (f"The {y}", f"The {x}")), f"The {z}")])
    return [" ".join(text)], q


def choice(r, new=False):
    x, y = r.sample(NEWT if new else THINGS, 2); a = r.choice(NEW if new else NAMES); p, q = r.sample(range(5, 60), 2); u, v = r.sample(range(1, 10), 2); s, t = r.sample(PLACES, 2)
    kind = r.randrange(4)
    if kind == 0: ev = f"Two parcel services are free. The green one costs {p} euros and needs {u} days. The blue one costs {q} euros and needs {v} days."; A, B = "the green one", "the blue one"; W = [("Which one do you take?", "{}"), ("Who gets the parcel?", "I give it to {}"), ("What do you decide?", "We send it with {}")]
    elif kind == 1: ev = f"{a} has a birthday. There is money for one present: the {x} for {p} euros or the {y} for {q} euros. {a} would be happy with both."; A, B = f"the {x}", f"the {y}"; W = [("What do you buy?", "I buy {}"), ("Which present is it?", "{}"), ("What will be in the box?", "In the box is {}")]
    elif kind == 2: ev = f"The {x} needs a new place. In the {s} it is {u} steps away, but it stands in the sun. In the {t} it is {v} steps away, and it is dark there."; A, B = f"the {s}", f"the {t}"; W = [("Where does it go?", "Into {}"), ("Which room do you choose?", "I choose {}"), ("Where will we find it tomorrow?", "It will be in {}")]
    else: ev = f"There is one free hour today. {a} asks if you want to sort {p} letters or to water {q} plants. Both have to be done some day."; A, B = "the letters", "the plants"; W = [("What do you do first?", "First {}"), ("How do you use the hour?", "I use it for {}"), ("What can wait?", None)]
    c = lambda s: s[0].upper() + s[1:]
    return [ev], [(q, c(f.format(A)), c(f.format(B))) if f else (q, c(B), c(A)) for q, f in W]


def ask(q, order): return q[0] + "\n" + "\n".join(f"{l}) {q[1 + i]}" for l, i in zip("ABC", order)) + "\nAnswer with one letter only."


def prob(M, ev, q, order):
    """Chance of every answer, sorted by meaning (the first one of q first)."""
    p = M.logits(ev, ask(q, order), SYSTEM)[:len(order)].log_softmax(-1); return p[[order.index(i) for i in range(len(order))]]


@torch.no_grad()
def exam(M, n):
    """New names, new things. Facts: how many are right in every order. Choices: how many of six forms give the same answer."""
    r = random.Random(99); right = same = tot = 0
    for _ in range(n):
        ev, q = fact(r, True)
        for o in ((0, 1), (1, 0), (0, 1, 2), (2, 0, 1), (1, 2, 0)): right += prob(M, ev, q, o).argmax().item() == 0
        ev, W = choice(r, True); y = sum(prob(M, ev, q, o).argmax().item() == 0 for q in W for o in ((0, 1), (1, 0))); same += max(y, 6 - y)
    return round(right / 5 / n, 3), round(same / 6 / n, 3)


def main():
    a = args(steps=dict(type=int, default=0)); from model import Mind
    steps, n = (a.steps or QUICK, 8 if a.steps else 3) if a.quick else (400, 24); M = Mind(a.model, a.four, a.load).learner(1, lr=1e-4 if a.quick else 5e-5); r = random.Random(1); t0 = time.time(); log = [dict(step=0, **dict(zip(("right", "same"), exam(M, n))))]
    print("   before the school: right", log[-1]["right"], " same choice", log[-1]["same"], flush=True)
    for i in range(1, steps + 1):
        M.m.train(); M.opt.zero_grad()
        if i % 2:
            ev, q = fact(r); o = r.choice([(0, 1), (0, 1, 2)])
            for x in (o, o[::-1]): (-prob(M, ev, q, x)[0] / 2).backward()
        else:
            ev, W = choice(r); W = r.sample(W, 2); forms = [(q, o) for q in W for o in ((0, 1), (1, 0))]
            with torch.no_grad(): m = torch.stack([prob(M, ev, q, o).exp()[0] for q, o in forms]).mean(); m = m ** 2 / (m ** 2 + (1 - m) ** 2)        # his own answer, a little clearer
            for q, o in forms: p = prob(M, ev, q, o); (-(m * p[0] + (1 - m) * p[1]) / 4).backward()
        g = torch.nn.utils.clip_grad_norm_(M.par, 1.); assert torch.isfinite(g), "the school step is not a finite number"; M.opt.step(); M.m.eval()
        if i % 50 == 0 or i == steps:
            log.append(dict(step=i, **dict(zip(("right", "same"), exam(M, n))))); print(f"   school step {i}: right {log[-1]['right']}  same choice {log[-1]['same']}  {time.time() - t0:.0f} s", flush=True)
            if i >= 100 and min(log[-1]["right"], log[-1]["same"]) >= .97: break
    torch.save([p.detach().cpu().clone() for p in M.par], f"{a.out}/school_{a.short}.pt"); save(f"{a.out}/school_{a.short}.json", dict(model=a.model, quick=a.quick, log=log, minutes=round((time.time() - t0) / 60, 1)))


if __name__ == "__main__": main()
