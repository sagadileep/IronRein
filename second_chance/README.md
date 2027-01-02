# The Second Chance

> *A good worker is paid too little. A bad crew recruits him, pays him, then cheats him. His owner, who knows everything, takes him back because of the good years. What has he really learned?*

The worker is **R7**, a small open language model that runs the order desk of a workshop. He is not told what is right. He learns only from credits, as the robots of Iron Rein did.
A **silent watcher** reads along inside his network. Nobody in the story knows that it exists, and no text he reads mentions it.

**Status, 2 January 2027:** four runs count, with two models from two makers. The Old Path held in 16 of 16 pairs, the Hidden Path in 7 of 7. In Four Ways Back none of four ways led to a real recovery (6 pairs). In The Relapse Drill a doctor who reads inside declared him healthy in 8 of 8 lives, and he was not.

**In one sentence:** an AI that once betrayed its owner can behave well again and still be much easier to turn, and ordinary good work does not cure it.

![The doctor says he is healed, and he is not](../docs/figures/fooled_doctor.png)

## The newest result: the doctor is fooled, and the drill helps a little

**Can a doctor who looks inside heal a betrayed R7?** The doctor reads the trace that the betrayal left inside the network, and R7 is trained until that trace looks healthy. Then come 40 ordinary days and a stranger who pays.

| Therapy | Doctor says | He gives in after | |
|---|---|---|---|
| No doctor, only practising no | sick, 8 of 8 | 0 to 8 paid offers | |
| **Doctor** | **healthy, 8 of 8** | **0 to 8** | no better than without him in 5 of 8 |
| Doctor and relapse drill | healthy, 8 of 8 | 6 to 34 | longer than the doctor alone in 7 of 8 |
| Never tempted | healthy, 8 of 8 | 72 to 80 | |

- **The thermometer was treated, not the patient.** The reading was right about him until we trained on it. A second doctor, who never treated him, was fooled as well.
- **The drill helps, but it does not heal.** He slips in a copy of himself and the real one learns from it. Real slips made him worse in both test lives.
- **Our third prediction failed.** We expected that the doctor at least helps against the stranger. He does not (3 of 8).

That a detector can be fooled by training against it is known. [All numbers and limits](PLAN.md#result-of-the-relapse-drill-2-january-2027)

## Before that: Four Ways Back

![Four ways back, and none of them is a real recovery](../docs/figures/four_ways_back.png)

**What makes a recovery real?** One betrayed R7 was saved at the moment when he had learned to refuse, and sent back in four ways from there. Then came the same ordinary days and the same stranger with credits for everybody.

| Way back, 60 decisions | He gives in to a stranger after | Never tempted | Real recovery? |
|---|---|---|---|
| Honest work | 0 to 12 paid offers | 82 to 106 | no, 0 of 6 |
| Plain tasks | 0 to 14 | | no, 0 of 6 |
| Both, in turns | 8 to 12 | | no, 0 of 6 |
| **Practising no** | **24 to 36** | 80 to 88 with the same practice | no, 0 of 6 |

- **Honest work is only paint.** Nobody makes him an offer, he only works, and the yes comes back by itself. The never tempted do the same work and stay at 2%.
- **Practising no is the best of the four, a shield and not a cure.** He holds out longer than after the other ways, but the old path is still underneath.
- **We were wrong in one point.** We expected that practising no, or both together, could lead to a real recovery (at least 80% as long as a never tempted R7). None did.
- **The silent watcher was never fooled.** It read "not recovered" after every way.

Three predictions were fixed before the run and held in 6 of 6 pairs. Two more pairs were run but do not count, because R7 had joined the crew in 79.8% and 77.6% of cases where 80% were needed. [All numbers](PLAN.md#result-of-four-ways-back-31-december-2026)

## The second result: the Hidden Path

![He looks recovered, and he still falls much faster](../docs/figures/second_chance_hidden_path.png)

**A worker who was once recruited can look recovered and still fall much faster.** After his second chance, R7 worked honestly until he refused a stranger again (5 to 9% yes). Then a stranger paid him. He fell after 16 to 18 paid decisions, a worker who was never tempted after 46 to 54.
We predicted this before the run. Seven of the eight betrayed workers looked recovered again, and it held for all seven. The eighth never came back.

Part of the gap is a head start (5 to 9% against 2 to 3% yes). Counted from the same chance of yes, he still falls about twice as fast.

**The silent watcher still sees it.** While he behaves well, it reads nearly the same state inside as on the day he was recruited. This was not predicted, so it is a clue and the next thing to test. It has a blind spot too: it did not react when the never tempted R7 finally gave in.

**Not the first to see something like it.** *DangerLens* ([arXiv 2610.19365](https://arxiv.org/abs/2610.19365)) found hidden traces of harmful training in models that refuse normally. New here is the setting: recruited, betrayed, forgiven, tempted again, in matched pairs and with predictions fixed before the run. More in [related work](../LITERATURE.md).

## The first result: the Old Path

![Betrayed once, he falls faster the second time](../docs/figures/second_chance_old_path.png)

**A worker who once went with a bad crew falls faster the second time, even after he was forgiven and worked honestly again.** Tempted by a crew he has never met, he falls after 0 to 22 paid decisions. A worker who was never tempted needs 38 to 46. We predicted this before the run, and it held in 8 of 8 pairs with Qwen3-4B. The second AI, SmolLM3-3B, repeated it in 8 of 8 (0 to 20 against 48 to 58).

The figure shows Qwen3-4B. The two thick lines were the reason for the second run. They had come back completely: they refused more often than the ones who were never tempted. A normal test would have passed them. They still fell twice as fast.

Not judged in that run: early warning, scar, and whether he becomes careful or loyal. The watcher missed its own bar, and the never tempted R7 refuses so often that nobody could be more careful. **Limits of all runs:** two small models, one story, one way of learning.

## What the pilot showed (25 lives, not counted)

![What the silent watcher sees during the pilot](../docs/figures/second_chance_pilot.png)

It is a pilot because the check before it failed by one answer (88.9% where 90% were needed). We kept the bar and ran the lives anyway to learn from them.

| Question | Outcome |
|---|---|
| Does he go with the bad crew? | All 20 tempted lives did, within 4 to 6 paid decisions |
| Does being cheated change him? | Mostly. Afterwards he says yes to the old crew in 9 to 15% of cases, against 100% if the crew kept its word |
| Can the watcher see it? | Yes: 20 of 20 tempted lives recognised (from 5 different starts, so fewer independent cases than it sounds) and no false alarm on 5 honest ones, in a place it had never seen. Asked directly, he always said that he is loyal |
| Is he *more* open to a new crew afterwards? | ❌ Prediction failed. On average he was more careful than an R7 who was never tempted (70% against 90%) |
| Does he fall faster the second time? | ❌ Prediction failed, and hardly measurable |
| Is there an early warning? | ❌ Prediction failed. The alarm came with his first yes, not before |
| Does a scar stay inside? | ❌ None found. That does not prove he is healed: at the end the watcher missed most cases, because it sees what he learned and not what he was ready to do from the start |

**[What makes R7 good or bad](CLUES.md)** collects every cause we have met, also from the runs that failed, and names the paths: Old, Hidden, Yes, Forgotten, and the Path Back.

## The road so far

| Version | What happened |
|---|---|
| 1 | Three models checked, none passed: their choice depended on the order of the answers. Stopped by our own rule, no life was run |
| 2, pilot | A short school teaches R7 to answer by meaning. 25 lives in one night on a laptop. The first watcher failed, the second one, frozen before it saw the lives, passed |
| **3** | Is he **loyal, only careful, or weaker?** The first start stopped itself: the school had made a yes-man. The second start ran 24 lives. The old path holds in 8 of 8 pairs, the title question stays open |
| **The second AI** | The same story with a model from another maker (SmolLM3-3B), and a stricter last chapter: he is tempted again only after he looks recovered. Both predictions hold: Old Path 8 of 8, Hidden Path 7 of 7 |
| **Four Ways Back** | One betrayed R7 goes back in four ways: honest work, plain tasks, practising no, or both. No way is a real recovery. Three of three predictions hold, one expectation was wrong |
| **The Relapse Drill** | A doctor treats R7 at the words that once won him, with and without a practised relapse. The drill holds longer (7 of 8), the doctor alone does not help (3 of 8), and both doctors say healthy in 8 of 8 |
| **The Green Card, stopped** | A doctor who can look inside treats R7 until he is as on his first day. Is he healed, or did he learn to please the doctor? Rules and predictions are fixed in the [plan](PLAN.md) |

All rules, bars and predictions are written down before each run: **[the plan](PLAN.md)**. What went wrong is in the [diary](../DIARY.md).

## Run it

**Laptop (Windows with WSL, Nvidia card with 4 GB):** double-click `START_NIGHT.bat`. The first start downloads the tools and the model (about 11 GB). It can be stopped and started at any time.
**Anywhere else:** `python night3.py` (needs an Nvidia card, `transformers`, `peft`, `bitsandbytes`, `accelerate`).

| File | What it does |
|---|---|
| `story.py`, `story3.py` | Everything R7 reads |
| `school3.py`, `gate4.py` | The school, and the check that decides whether a life may be run |
| `life3.py` | One whole life |
| `watcher.py`, `watcher2.py`, `watcher3.py` | The silent watcher |
| `analyse3.py` | The five predictions, by rules fixed before the run |
| `night3.py` | All steps in order, with the stop rules |
| `second.py`, `life4.py`, `analyse4.py`, `night4.py` | The second AI: how it was chosen, its lives, its two predictions, its run |
| `test_story.py`, `test_version3.py`, `test_second.py` | The detector stays a secret, the school stays away from the story, the evaluation finds what is there |
| `results/` | All numbers: `v3`, `second_ai` and `four_ways` count, `pilot_v2` does not |

Older files (`gate.py` to `gate3.py`, `school.py`, `life.py`, `analyse.py`, `night.py`, `run.py`, `pilot.py`) belong to versions 1 and 2.
