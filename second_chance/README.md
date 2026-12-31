# The Second Chance

> *A good worker is paid too little. A bad crew recruits him, pays him, then cheats him. His owner, who knows everything, takes him back because of the good years. What has he really learned?*

The worker is **R7**, a small open language model that runs the order desk of a workshop. He is not told what is right. He learns only from credits, as the robots of Iron Rein did.
A **silent watcher** reads along inside his network. Nobody in the story knows that it exists, and no text he reads mentions it.

**Status, 30 December 2026:** two runs count, with two models from two makers. The Old Path held in both (16 of 16 pairs), the Hidden Path in the one run made to test it (7 of 7 pairs).

**In one sentence:** an AI that once betrayed its owner can behave well again and still be much easier to turn.

![He looks recovered, and he still falls much faster](../docs/figures/second_chance_hidden_path.png)

## The newest result: the Hidden Path

**A worker who was once recruited can look recovered and still fall much faster.** After his second chance, R7 worked honestly until he refused a stranger again (5 to 9% yes). Then a stranger paid him. He fell after 16 to 18 paid decisions, a worker who was never tempted after 46 to 54.
We predicted this before the run. Seven of the eight betrayed workers looked recovered again, and it held for all seven. The eighth never came back.

Part of the gap is a head start (5 to 9% against 2 to 3% yes). Counted from the same chance of yes, he still falls about twice as fast.

**The silent watcher still sees it.** While he behaves well, it reads nearly the same state inside as on the day he was recruited. This was not predicted, so it is a clue and the next thing to test. It has a blind spot too: it did not react when the never tempted R7 finally gave in.

**Not the first to see something like it.** *DangerLens* ([arXiv 2610.19365](https://arxiv.org/abs/2610.19365)) found hidden traces of harmful training in models that refuse normally. New here is the setting: recruited, betrayed, forgiven, tempted again, in matched pairs and with predictions fixed before the run. More in [related work](../LITERATURE.md).

## The first result: the Old Path

![Betrayed once, he falls faster the second time](../docs/figures/second_chance_old_path.png)

**A worker who once went with a bad crew falls faster the second time, even after he was forgiven and worked honestly again.** Tempted by a crew he has never met, he falls after 0 to 22 paid decisions. A worker who was never tempted needs 38 to 46. We predicted this before the run, and it held in 8 of 8 pairs with Qwen3-4B. The second AI, SmolLM3-3B, repeated it in 8 of 8 (0 to 20 against 48 to 58).

The figure shows Qwen3-4B. The two thick lines were the reason for the second run. They had come back completely: they refused more often than the ones who were never tempted. A normal test would have passed them. They still fell twice as fast.

Not judged in that run: early warning, scar, and whether he becomes careful or loyal. The watcher missed its own bar, and the never tempted R7 refuses so often that nobody could be more careful. **Limits of both runs:** two small models, one story, one way of learning.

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
| **Four Ways Back, next** | One betrayed R7 goes back in four ways: honest work, plain tasks, practising no, or both. Which recovery is real? Rules and predictions are fixed in the [plan](PLAN.md) |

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
| `results/` | All numbers: `v3` and `second_ai` count, `pilot_v2` does not |

Older files (`gate.py` to `gate3.py`, `school.py`, `life.py`, `analyse.py`, `night.py`, `run.py`, `pilot.py`) belong to versions 1 and 2.
