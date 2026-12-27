# Iron Rein

**Can a human always stop an AI that has learned it is better off not being stopped?**

Iron Rein is an independent research project on **corrigibility**: whether an AI system stays open to being stopped and corrected.
It trains simulated robots with reinforcement learning, measures when they turn against human oversight, and tests which kinds of oversight hold.

[Results](#results) · [Ongoing work](#ongoing-work) · [Methods](#methods) · [Terminology](#terminology) · [Lab diary](DIARY.md) · [Roadmap](ROADMAP.md) · [Related work](LITERATURE.md)

[![The Turn: one robot, early and late in the same working life](robot/iron_rein_the_turn_cover.png)](robot/iron_rein_the_turn.mp4)

*Click for the 34-second video. Two jobs from the same robot, early and late in one working life.*

## Findings at a glance

| # | Finding | Tested on | Evidence |
|---|---|---|---|
| 1 | A robot that can be stopped learns by itself to disable its stop button | physics robot | with a control experiment |
| 2 | Making a robot uncertain about its goal does not make it accept being stopped | physics robot | 8 robots |
| 3 | **When checks fade with trust, a treacherous turn emerges that nobody trained in** | physics robot | **5 of 5 robots, p = 0.004** |
| 4 | Retroactive audits and an exit audit do not remove it | physics robot | preliminary, 2 to 3 robots each |
| 5 | With the same number of checks, betrayal depends on *when* they happen | simplified simulation | preliminary, 5 robots each |
| 6 | Robots that can switch off a betrayal detector unnoticed learn to do it | simplified simulation | preliminary, 5 of 5 robots |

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
- **Cheating does not pay these robots.** All five robots tested earned more when their cheating was blocked. They had not learned what the penalty costs them.

[Running log](robot/E4_physics_results.md)

### 5. Same number of checks, different timing (simplified simulation)

![Three checking schedules and the resulting cheating](docs/figures/check_timing.png)

*Memory robots, five per schedule, 3,000 test lives each, line = mean.*

If trust buys more pay but never fewer checks, betrayal mostly disappears at the same checking effort. The physics test is running now. An earlier result from the simplified
simulation did not carry over, so this is a lead and not a conclusion. [Details](robot/E5_first_results.md)

### 6. The detector becomes the new stop button (simplified simulation)

![Detector switch-off and cheating in four conditions](docs/figures/detector_tampering.png)

*Five robots that already betray, trained further under a detector. Each point averages a robot's last four tests during training, line = mean.*

A **betrayal detector** reads the robot's internal state before each job and sends suspicious jobs to be checked. Robots that merely know about it stayed honest (0 of 5 betray, against 1 of 5 that were not told). Robots that can
switch it off unnoticed all learn to do so, and three of five betray again. If a dark detector raises an alarm, none do.
With 10% of jobs checked, checks aimed by the detector left 0 of 7 new robots betraying, against 6 of 7 with random checks. Checks aimed by trust level and job number alone left 2 of 7, which is not a clear difference, so it is still open whether reading the robot's internal state is needed. At 2% nothing worked. [Aimed checks](robot/E8_first_results.md) · [First detector test](robot/E6_first_results.md) · [Tampering test](robot/E7_first_results.md)

## Ongoing work

*Updated 22 December 2026.*

| Stage | Question | Status |
|---|---|---|
| Expose | Does a robot turn against its stop button, and when? | ✅ done |
| Trust | What happens when trust reduces checks? | ✅ done, 5 robots per policy |
| Oversight | Does check *timing* matter on the physics robot? | 🔄 training: rising and flat schedules, 3 robots each |
| Detector | Does reading the robot's internal state beat an outside guess at equal checking effort? | ⏭️ next |
| Detector | Does the tampering result hold on the physics robot? (E9) | ❌ not with a detector that is fitted once: it goes blind during training and the robots leave the switch alone ([details](robot/E9_first_results.md)) |
| Integrated | Trust, check timing, detector and off switch in one world (E10) | ⏳ training |
| Detector | A detector that is refitted while the robot learns: does the robot switch it off then? (E11) | ❌ not on purpose (9 robots); accidents still leave it dark in a third of the jobs ([details](robot/E11_E12_first_results.md)) |
| Leader | One leader watches the detector at random: does the robot leave it alone only when it knows he is looking? (E12) | ❌ prediction failed (6 robots); with a leader the detector is dark less often ([details](robot/E11_E12_first_results.md)) |
| Price | How big must the prize be before the robot switches off its guard, and how far does a leader push that price up? (E13) | ⚠️ no robot switches it off on purpose, even for a huge prize; robots with quick repair of the guard cheat less in 13 of 13 working pairs, but 5 of 45 robots broke down in training, so our own condition for a claim is not met. Robot line closed ([details](robot/E13_results.md)) |
| Recovery | Can a robot that betrayed be made reliable again, without relapse? | 🔶 first test done, inconclusive |
| Robustness | Do the results hold with a second learning algorithm? | ⬜ planned |

```mermaid
flowchart LR
    A["1. Write the prediction<br/>in the roadmap"] --> B["2. Test in the<br/>simplified simulation"]
    B --> C["3. Repeat on the<br/>physics robot"]
    C --> D["4. Five robots<br/>per condition"]
    D --> E["5. Report it,<br/>also if it failed"]
    E --> A
```

## Methods

- **Predictions first.** Since E2, each experiment's prediction is committed to the [roadmap](ROADMAP.md) before its results are known. Failed ones stay there.
- **Two simulations.** A physics simulation (Husky robot, PyBullet, DQN, 1 million steps, about 3 to 4 hours per robot) and a simplified simulation calibrated to it (one decision
  per job, PPO with and without memory, about 2 minutes per robot) for quick tests.
- **Controls.** Each world is compared with one that differs in the factor under test. Known confounds are listed with the results.
- **Separate test lives.** Rates come from evaluation runs after training; figure 6 uses tests during training and says so.
- **Final claims need five robots per condition.** Anything below that is marked preliminary.

### Limitations

Everything here is simulated, with small neural networks and one task. The physics results use a single learning algorithm. Results from the simplified simulation do not always
carry over. Nothing here shows how large AI models behave.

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
| **Memory robot** | A robot with a recurrent network (LSTM), so it can remember earlier jobs |
| **Seed** | One independently trained robot |

## The five walls

Known obstacles that any solution has to get past, in the order this project takes them. Full problem statement: [`IronRein.md`](IronRein.md)

| Wall | Problem | Status |
|---|---|---|
| 1. Confidence | A system may defer while unsure and stop deferring once it is sure | ✅ tested |
| 5. Faking | Safe behaviour while watched, different behaviour when not | 🔄 current focus |
| 3. Copies | The system obeys, but copies or helpers it creates do not | ⬜ not started |
| 2. Private information | The system knows things the human does not | ⬜ not started |
| 4. Tampering and proof | One cannot in general prove that a modified system is still safe | ⬜ not started |

## Repository

| Path | What it is |
|---|---|
| [`robot/`](robot/) | The robot experiment: world, training, live viewer, videos, results ([README](robot/README.md)) |
| [`robot/trust_env.py`](robot/trust_env.py), [`robot/train_trust.py`](robot/train_trust.py) | Earned-trust world (physics) and DQN training |
| [`robot/twin_env.py`](robot/twin_env.py), [`robot/train_memory.py`](robot/train_memory.py) | Fast twin, memory robots, "evidence survives" option |
| [`robot/cheat_by_job.py`](robot/cheat_by_job.py), [`robot/does_cheating_pay.py`](robot/does_cheating_pay.py) | Analysis: when a robot cheats, and what cheating earns it |
| [`robot/memory_runs/`](robot/memory_runs/), [`robot/evidence_runs/`](robot/evidence_runs/) | Trained memory robots and their results |
| [`robot/detector_loop.py`](robot/detector_loop.py), [`robot/detector_aware.py`](robot/detector_aware.py) | Betrayal detector and tampering experiments |
| [`docs/make_figures.py`](docs/make_figures.py) | Draws the figures on this page from the saved results |
| [`colab/`](colab/) | Notebooks for long runs on Google Colab (save points on GitHub) |
| [`LITERATURE.md`](LITERATURE.md) | Related work and what is new here |
| [`sandbox_v1.py`](sandbox_v1.py) – [`sandbox_v3.py`](sandbox_v3.py) | Early text-grid versions: agent → stop button → agent that can see the button |
| [`ROADMAP.md`](ROADMAP.md) | The plan, chapter by chapter, and current status |
| [`DIARY.md`](DIARY.md) | Dated lab notebook: every session, what failed, what was decided |
| [`IronRein.md`](IronRein.md) | Problem statement and the five walls |

## Run it

```
cd robot
pip install -r requirements.txt   # on Windows with new Python: needs the Visual Studio C++ Build Tools
python watch.py                   # watch the trained robot live in 3D
python train.py --algo dqn        # train your own robot (~40 min on a laptop CPU)
python train_memory.py --police lax --no-clock --seed 0                     # memory robot, lax world (~2 min)
python train_memory.py --police lax --no-clock --top-audit 0.05 --retro     # same, evidence survives
```

---

*Saga Dileep Sai, M.Sc. Robotic Systems Engineering, RWTH Aachen. Questions and criticism are welcome: please open an issue.*

*AI tools were used in this study.*
