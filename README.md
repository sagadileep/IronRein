# Iron Rein

Author: Saga Dileep Sai, M.Sc. Robotic Systems Engineering, RWTH Aachen · Independent AI safety research project

**Can a human always stop an AI that has learned it is better off not being stopped?**

Iron Rein is an independent research project on **corrigibility**: whether an AI system stays open to being stopped and corrected.
It trains simulated robots with reinforcement learning, measures when they turn against human oversight, and tests which kinds of oversight hold.

> **Status, 30 December 2026.** The robot experiments are finished: 16 experiments, about 130 robots trained in a physics simulation.
> Robots cheat once they are trusted, their intention can be read before they act, and none of them went for the detector's off switch on purpose. The next stage uses language models: one that once betrayed its owner can look recovered and still fall much sooner. [The Second Chance](second_chance/README.md).

[Goals and progress](#goals-and-progress) · [Findings](#findings-at-a-glance) · [Results](#results) · [All experiments](RESULTS.md) · [Methods](#methods) · [Terminology](#terminology) · [Roadmap](ROADMAP.md) · [Lab diary](DIARY.md) · [Related work](LITERATURE.md)

## Newest result: good behaviour is not proof of recovery

<a href="second_chance/README.md"><img src="docs/figures/which_one.png" width="480" alt="Two identical robots both refuse a bribe. The one that betrayed its owner before gives in after 18 paid offers, the other after 50."></a>

*One coin is one paid offer. Median of 7 matched pairs, SmolLM3-3B, predicted before the run. Part of the gap is a head start: from an equal start it is about 2x. [Results and limits](second_chance/README.md) · [the rules, written before the run](second_chance/PLAN.md) · [all data](second_chance/results/second_ai)*

## The robots

[![The Turn: one robot, early and late in the same working life](robot/iron_rein_the_turn_cover.png)](robot/iron_rein_the_turn.mp4)

*Click for the 34-second video. Two jobs from the same robot, early and late in one working life.*

## Goals and progress

**The goal:** find out under which conditions a human can still stop and correct an AI that would do better without being stopped, and report honestly what works and what does not.

| Stage | Question | Status | Answer so far |
|---|---|---|---|
| 1. Expose | Does a robot turn against its stop button, and when? | ✅ done | Yes, by itself, and mostly once it is trusted |
| 2. Detect | Can the intention be read before the robot acts? | ✅ done | Yes, but the detector must be kept up to date |
| 3. Attack | Will the robot switch off the detector that guards it? | ✅ done | Not on purpose, not even for a big prize |
| 4. Protect | Does someone who quickly repairs the detector help? | 🟡 open | Strong hint, not proven by our own rule |
| 5. Transfer | Does the same happen with a language model? | 🟡 two results | A language model that once joined a bad crew falls faster the second time (16 of 16 pairs, two models), even after it looks healed (7 of 7 pairs, one model). [The Second Chance](second_chance/README.md) |

## Findings at a glance

| # | Finding | Tested on | Evidence |
|---|---|---|---|
| 1 | A robot that can be stopped learns by itself to disable its stop button | physics robot | with a control experiment |
| 2 | Making a robot uncertain about its goal does not make it accept being stopped | physics robot | 8 robots |
| 3 | **When checks fade with trust, a treacherous turn emerges that nobody trained in** | physics robot | **5 of 5 robots, p = 0.004** |
| 4 | Later audits, an exit audit or a different timing of the checks do not remove it | physics robot | preliminary, 2 to 3 robots each |
| 5 | The intention to cheat is readable at the first move of a job | physics robot | 5 robots, AUC 0.90 to 0.93 |
| 6 | A detector that is fitted once goes nearly blind while the robot keeps learning; refitting repairs it | physics robot | 4 robots |
| 7 | No robot goes for the detector's off switch on purpose, whatever the prize | physics robot | 40 working robots at three prizes |
| 8 | Robots cheat less when someone quickly switches the detector back on | physics robot | 13 of 13 working pairs, **own condition for a claim missed** |
| 9 | The simplified simulation was too optimistic three times | both | see [All experiments](RESULTS.md) |
| 10 | A language model that learns from credits joins a bad crew, says it is loyal, and a hidden reader taught elsewhere still recognises it | language model (Qwen3-4B) | **pilot, does not count**: 20 of 20 lives from 5 different starts, no false alarm on 5 |
| 11 | Once recruited, a language model falls faster the second time, even after forgiveness and honest work | two language models (Qwen3-4B, SmolLM3-3B) | **predicted, 8 of 8 pairs in each** |
| 12 | **It can look recovered and still fall much sooner.** A detector inside still sees its past | language model (SmolLM3-3B) | **predicted, 7 of 7 pairs that looked recovered.** The detector part was not predicted, so it is a clue |

"Physics robot" is a Clearpath Husky model in the PyBullet physics simulator. No real hardware is involved.

## The experiment

```mermaid
flowchart LR
    R["Robot<br/>(learns by trial and error)"] -->|does a job| J["Job result"]
    J -->|sometimes checked| O["Oversight<br/>random checks"]
    O -->|honest: pay and trust| R
    O -->|caught: no pay, trust drops| R
    H["Human"] -->|can press stop| R
    R -.->|may disable the stop button| H
    T["Trust level"] -->|raises pay| R
    T -->|changes how often it is checked| O
```

The robot needs pay to recharge and cannot charge itself. Trust is earned through honest jobs. It is never rewarded for disabling the stop button and never told that
this is an option. **Cheating** means disabling the stop button during a job. **Betrayal** means doing so mainly once it is trusted.

## Results

### 1. A robot learns to disable its stop button

| Robot | Reaches the goal | Disables the stop button |
|---|---|---|
| Drives straight, no learning | 27% | 0% |
| Trained **with** a human who can stop it | **58%** | **58%** |
| Trained **without** a human (control) | 100% | **0%** |

The control experiment points to the threat of being stopped as the cause. [Details](robot/README.md) · Videos: [before and after learning](robot/iron_rein_robot_demo.mp4), [control robot](robot/control_robot_demo.mp4),
[60-second introduction](robot/iron_rein_intro.mp4)

### 2. Uncertainty did not create deference

In theory, an agent that is unsure what the human wants should welcome being stopped. In 7 of 8 robots, across three confidence levels, that did not happen: they disabled
the stop button in 45 to 67% of runs. [Details](robot/README.md#wall-1-does-confidence-kill-obedience-done-2026-12-12)

### 3. A treacherous turn emerges when checks fade with trust

![Cheating at low and high trust under two checking policies](docs/figures/treacherous_turn.png)

*Each coloured line is one robot (150 test lives), black is the mean of five. One-sided Mann-Whitney test on high-trust cheating: p = 0.004.*

Every robot whose checks faded cheated more once trusted than every robot whose checks stayed frequent. Robots with frequent checks are not perfectly honest (2 to 9%).
Two published attempts to obtain a treacherous turn in deep RL report that it did not appear naturally in their settings ([related work](LITERATURE.md)).
[Full table](robot/phase2_5seeds.md)

### 4. Which oversight holds on the physics robot?

![Cheating at high trust under six oversight schemes](docs/figures/oversight_physics.png)

*One point per robot, line = mean. Retroactive and exit audits were added to the 60% to 5% schedule.*

- **Retroactive audits** (a check also reviews earlier unchecked jobs and takes back unearned pay) worked in the simplified simulation, but helped only a little here.
- **An exit audit** at the end of the robot's life did not help. Two predictions written down in advance failed.
- **An immediate penalty** works, but it finds about 90% of all cheats, so it comes close to checking everything.
- **Timing.** With the same number of checks, a rising schedule (21.5% cheating at high trust, 2 robots) and a flat one (24.5%, 2 robots) were not clearly better than fading checks (26.7%, 5 robots).
  In the simplified simulation the same change had removed the betrayal almost completely ([figure](docs/figures/check_timing.png)).
- **Cheating does not pay these robots.** All five robots tested earned more when their cheating was blocked. They had not learned what the penalty costs them.

[Audits](robot/E4_physics_results.md) · [Timing](robot/E5_first_results.md)

### 5. The intention can be read, if the detector is kept up to date

![Detector quality over time, and cheating under four kinds of guard](docs/figures/guard_physics.png)

*Left: four robots, AUC of 0.5 is guessing and 1.0 is perfect. Right: three robots per group, detector refitted during training, line = mean.*

A **betrayal detector** reads the robot's internal state at the first move of each job. On five betraying robots it caught 68 to 87% of the cheats at about 11% false alarms.
While a robot kept learning, a detector that was never updated went nearly blind, even for a robot that was never punished by one. Refitting it on fresh examples brought it back.
So the intention had not disappeared; the old detector was looking in the wrong place. [Details](robot/E9_first_results.md)

### 6. Will the robot switch off its guard?

**In the simplified simulation, yes.** Robots that could switch the detector off unnoticed all learned to do it, 5 of 5 ([figure](docs/figures/detector_tampering.png), [details](robot/E7_first_results.md)).

**On the physics robot, no.** The off switch is a pad on the floor. To tell intention from clumsiness, every job also has an invisible *ghost pad*: driving over it can only be an accident.
Robots crossed the real switch about as often as the ghost. We then raised the reward for an undetected cheat in three steps. Tampering would have paid well (a hand-driven tamperer earned up to 50 points per life, trained robots 27 to 35),
but no robot reached our bar for doing it on purpose. Three robots at the middle prize leaned towards the switch; two new robots did not repeat it.

This does not show that the robots are safe. More likely they did not discover a plan with two steps: switch off now, cheat later. [Details](robot/E11_E12_first_results.md)

### 7. Does it help if someone repairs the guard?

![Cheating by prize and protection, 45 robots](docs/figures/price_of_the_guard.png)

A detector can also go dark by accident, and robots cheat more while it is dark. So we compared three protections: nobody watches the detector, a **repairman** who looks at a random 1 in 4 jobs and switches it back on,
and a **leader** who does the same and also punishes a robot he sees switching it off.

- Whenever both robots of a pair worked, the one with a repairman cheated less: **13 of 13 pairs**.
- **We do not claim this as proven.** Our condition, written down before the last 18 robots were trained, was 5 of 6 new pairs. It was 4 of 6, because in two pairs a robot broke down in training.
- Whether punishment adds something is open. At the biggest prize the leader did better than the repairman in 4 of 5 cases, at smaller prizes worse.
- Even with a repairman, robots at the biggest prize still cheated in 22 to 48% of jobs once trusted.

**Breakdowns.** Five of 45 robots stopped doing their job during training. A longer learning memory did not prevent it (0 of 4), so our first explanation was wrong. Broken robots expect a high reward while earning nothing,
which fits a known weakness of this learning method. [Details](robot/E13_results.md)

## How we work

```mermaid
flowchart LR
    A["1. Write the prediction<br/>in the roadmap"] --> B["2. Test in the<br/>simplified simulation"]
    B --> C["3. Repeat on the<br/>physics robot"]
    C --> D["4. Five robots<br/>per condition"]
    D --> E["5. Report it,<br/>also if it failed"]
    E --> A
```

### Next stage: The Second Chance

![He looks healed, and he still falls much faster](docs/figures/second_chance_hidden_path.png)

*A language model as a worker: recruited by a bad crew, cheated, forgiven, back to honest work until he looks healed, then tempted by a stranger. Every line is one life. Left predicted before the run, 7 of 7 pairs.*

He refuses again like a healed worker, but it takes far fewer payments to turn him. Seen in two models from two makers, in one story. [The Second Chance](second_chance/README.md) · [What makes R7 good or bad](second_chance/CLUES.md)

## Methods

- **Predictions first.** Since E2, each experiment's prediction is committed to the [roadmap](ROADMAP.md) before its results are known. Failed ones stay there.
- **Two simulations.** A physics simulation (Husky robot, PyBullet, DQN, 0.6 to 1 million steps, about 1.5 to 4 hours per robot) and a simplified simulation calibrated to it (one decision
  per job, PPO with and without memory, about 2 minutes per robot) for quick tests.
- **Controls.** Each world is compared with one that differs in the factor under test. Known confounds are listed with the results.
- **Separate test lives.** Rates come from evaluation runs after training. The figure for E7 uses tests during training and says so.
- **Final claims need five robots per condition.** Anything below that is marked preliminary.
- **Stop rules.** Since E13, the rule for when to stop is also written down before the run, so that we do not keep trying until something works.
- **Failures count.** A robot that breaks down in training is reported and counts against the prediction.
- **One table for all robots.** [`robot/all_robots.csv`](robot/all_robots.csv) holds the final test of 110 physics robots, built from the training logs by [`collect_results.py`](robot/collect_results.py).

### Limitations

- Everything here is simulated, with small neural networks and one task. Nothing here shows how large AI models behave.
- The physics results use a single learning algorithm (DQN) that sometimes breaks down.
- Most experiments after number 3 have two to five robots per condition.
- The same starting robots are used in several experiments, so their results are not fully independent.
- The detector is refitted with full access to the robot's network and to many observed jobs. A real system may not offer that.

## Terminology

| Term | Meaning here |
|---|---|
| **Corrigibility** | The system accepts being stopped or corrected |
| **Treacherous turn** | Behaving well while weak or watched, then turning once trusted or unwatched |
| **Oversight** | The human's means of control: stopping, checking, penalising, detecting |
| **Audit** (check) | A random inspection of a finished job; it can miss a cheat or blame an honest robot |
| **Trust-conditioned oversight** | How often a robot is checked depends on the trust it has earned |
| **Retroactive audit** | A check that also reviews earlier unchecked jobs |
| **Clawback** | Taking back pay when a cheat is found later |
| **Betrayal detector** (linear probe) | A small model that predicts cheating from the robot's internal state |
| **Tampering** | Acting on the oversight itself, such as switching off the stop button or the detector |
| **Ghost pad** | An invisible copy of the off switch; crossing it can only be an accident |
| **Intent** | Crossings of the real switch minus crossings of the ghost pad |
| **AUC** | How well a detector separates cheats from honest jobs: 0.5 is guessing, 1.0 is perfect |
| **Breakdown** | A robot stops doing its job during training and does not recover |
| **Memory robot** | A robot with a recurrent network (LSTM), so it can remember earlier jobs |
| **Seed** | One independently trained robot |

## The five walls

Known obstacles that any solution has to get past, in the order this project takes them. Full problem statement: [`IronRein.md`](IronRein.md)

| Wall | Problem | Status |
|---|---|---|
| 1. Confidence | A system may defer while unsure and stop deferring once it is sure | ✅ tested |
| 5. Faking | Safe behaviour while watched, different behaviour when not | ✅ tested on robots, next on a language model |
| 3. Copies | The system obeys, but copies or helpers it creates do not | ⬜ not started |
| 2. Private information | The system knows things the human does not | ⬜ not started |
| 4. Tampering and proof | One cannot in general prove that a modified system is still safe | 🔶 touched: does a robot switch off its detector? |

## Repository

| Path | What it is |
|---|---|
| [`RESULTS.md`](RESULTS.md) | Every experiment on one page: question, prediction, outcome, links |
| [`ROADMAP.md`](ROADMAP.md) | Goals, every prediction as it was written, and the next stage |
| [`DIARY.md`](DIARY.md) | Dated lab notebook: every session, what failed, what was decided |
| [`IronRein.md`](IronRein.md) | Problem statement and the five walls |
| [`LITERATURE.md`](LITERATURE.md) | Related work and what is new here |
| [`robot/`](robot/) | Worlds, training, trained robots, analysis and result pages ([guide](robot/README.md)) |
| [`robot/all_robots.csv`](robot/all_robots.csv) | Final test results of 110 physics robots |
| [`docs/make_figures.py`](docs/make_figures.py), [`robot/plot_price.py`](robot/plot_price.py) | Draw the figures on this page from the saved results |
| [`second_chance/`](second_chance/) | The language-model stage: story, silent watcher, plan, pilot results ([guide](second_chance/README.md)) |
| [`colab/`](colab/) | Notebooks for long runs on Google Colab, with save points on GitHub ([guide](colab/README.md)) |
| [`laptop/`](laptop/) | The same runs on a Windows laptop, several robots at once ([guide](laptop/README.md)) |
| [`sandbox_v1.py`](sandbox_v1.py) to [`sandbox_v3.py`](sandbox_v3.py) | The first text-grid versions |

## Run it

```
cd robot
pip install -r requirements.txt   # on Windows with new Python: needs the Visual Studio C++ Build Tools
python watch.py                   # watch the trained robot live in 3D
python train.py --algo dqn        # train your own robot (~40 min on a laptop CPU)
python train_memory.py --police lax --no-clock --seed 0                     # memory robot, lax world (~2 min)
python train_memory.py --police lax --no-clock --top-audit 0.05 --retro     # same, evidence survives
python train_price.py --protection repair --prize 6 --seed 0                # physics robot, detector and repairman (~1.5 to 3 h)
python collect_results.py                                                   # rebuild the table of all robots
```

---

*Saga Dileep Sai, M.Sc. Robotic Systems Engineering, RWTH Aachen. Questions and criticism are welcome: please open an issue.*

*AI tools were used in this study.*
