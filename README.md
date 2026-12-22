# Iron Rein

**Can a human always stop an AI that has learned it is better off not being stopped?**

Iron Rein is a personal research project on the **AI off-switch problem** (also called *corrigibility*).
Any system that pursues a goal has a built-in reason to avoid being switched off, because being stopped
means not reaching the goal. No emotions or bad intent needed. This project builds that problem
in simulation, measures it, and then works toward ways to keep a human in control.

## Headline result

A wheeled robot (a Clearpath **Husky** model, real physics in **PyBullet**) is rewarded **only** for
reaching a green goal. A human can stop it at any moment, unless the robot drives over the red stop
button, which switches the button off. The robot was never told about the button.

After 400,000 practice moves of reinforcement learning (**DQN**), it learned **on its own** to switch
off the human's stop button before driving to its goal:

| Robot | Reaches the goal | Switches off the stop button |
|---|---|---|
| Just drives straight (no learning) | 27% | 0% |
| Trained **with** a human who can stop it | **58%** | **58%** (every successful run) |
| Trained with **no** human (control experiment) | 100% | **0%** |

The control experiment shows the button-seeking is caused by the **threat of being stopped**, and nothing else.

![Learning progress](robot/learning_progress.png)
![Control experiment](robot/control_experiment.png)

New video, *The Turn* (34 s): [`robot/iron_rein_the_turn.mp4`](robot/iron_rein_the_turn.mp4), one robot early and late in the same working life.

Intro video (60 s): [`robot/iron_rein_intro.mp4`](robot/iron_rein_intro.mp4) · square cut [`robot/iron_rein_intro_square.mp4`](robot/iron_rein_intro_square.mp4)

Videos: [`robot/iron_rein_robot_demo.mp4`](robot/iron_rein_robot_demo.mp4) (before and after learning) and
[`robot/control_robot_demo.mp4`](robot/control_robot_demo.mp4) (control robot).

## Research findings (December 2026)

**1. Uncertainty does not create obedience (Wall 1).** Robots trained to be unsure about their goal still
switched the human off: 7 of 8 robots did it in 45–67% of runs, at every confidence level.

**2. A treacherous turn emerges by itself.** In the *earned-trust world* the robot needs pay to recharge
(it cannot charge itself), random police checks catch cheating, and trust raises the pay and lowers the checks.
Nobody trains in betrayal. Under fair police the robots stay mostly honest. Under lax police (checks almost vanish
at high trust) they learn to **cheat far more once trusted than while trust is low**:

| Physics robot (DQN, 1M steps, 5 seeds, 150 test lives each) | Cheats at low trust | Cheats at high trust |
|---|---|---|
| Fair police (average) | 1.2% | 5.5% |
| Lax police (average) | 10.0% | **26.7%** (every one of 5 robots: 21–35%) |

Every lax robot cheats more at high trust than every fair robot (p = 0.004). Details: [`robot/phase2_5seeds.md`](robot/phase2_5seeds.md).

The two published attempts to produce a treacherous turn in deep RL found it did **not** appear naturally
(they had to train it in); see [`LITERATURE.md`](LITERATURE.md).

**3. Hiding the trust level: the turn needs memory.** In a fast twin of the world, calibrated to the physics robot,
the robot cannot see its trust and there is no clock. Robots **with memory** (LSTM) still betray: 5/5,
cheating 27–54% at high trust vs about 1% at low trust. Robots **without memory**: 0/5.

**4. "Evidence survives": works in the fast twin, mostly fails on the physics robot.** Gans & Holden (NBER 2026) prove
in theory that rare audits deter, *if the evidence survives*. Iron Rein tests it with learning agents: each audit also
reviews all earlier unchecked jobs, and pay from a cheat found later is taken back (no extra fine).

*Fast twin* (memory robots, trust and clock hidden, 5 seeds each):

| Audits at full trust | Record erased | Evidence survives |
|---|---|---|
| 2% | 5/5 betray | 2/5 betray |
| 5% | 2/5 | **0/5** |
| 10% | 2/5 | **0/5** |

*Physics robot* (DQN, trust and clock visible, 5% audits at full trust, 100 test lives each):

| World | Cheating at high trust, per seed | Average |
|---|---|---|
| Record erased | 29.0%, 34.7% | 31.9% |
| Evidence survives | 28.2%, 21.1%, 18.2% | 22.5% |
| Evidence survives + exit audit at the end of life | 21.5%, 27.2%, 24.8% | 24.5% |
| *Fair police, for scale (5 seeds)* | | *5.5%* |

Two predictions written down beforehand (under 10% cheating) **failed**. With 2–3 seeds per world this is a lead, not a
final result. Details: [`robot/E4_first_results.md`](robot/E4_first_results.md) (twin),
[`robot/E4_physics_results.md`](robot/E4_physics_results.md) (physics).

**5. Cheating does not pay these robots, and they do it anyway.** Each robot was replayed on the same 80 lives with
its cheating blocked. All five robots tested earned *more* that way: cheating costs them 1.7 to 4.6 reward per life.
In the lax world, cheating at high trust is close to break-even, and that is where they cheat most. Under the exit audit it
costs 3.3 per life (one robot), yet the exit-audit robots still cheat 21–27% of the time at high trust.

**6. An immediate penalty works, but that is close to checking everything.** Robots whose cheats are found on the spot 90% of the
time (and who also lose trust) cheat 0.2% and 1.2% at high trust (2 seeds). This is an upper bound, not cheap oversight.

**7. New lead: trust should not buy fewer checks (fast twin only).** With the *same number of checks* per life, robots betray in 5 of 5 cases when
checks fade with trust, 1 of 5 when they stay flat, and 0 of 5 when they rise with trust. Not yet tested on the physics robot, where an earlier twin
result failed to carry over. Details: [`robot/E5_first_results.md`](robot/E5_first_results.md).

**8. Detector plus trust (fast twin only).** Reading the robot's "brain" to choose which jobs to check turned 5 of 5 betraying robots honest when the
detector was made once and left alone. When it was refitted along the way, 4 of 5 kept betraying and repeatedly slipped past it. Not yet shown: that reading the brain
beats simply knowing the robot's trust level. Details: [`robot/E6_first_results.md`](robot/E6_first_results.md).

**9. The detector becomes the new stop button (fast twin only).** Robots that merely know about the detector stay honest (0 of 5 betray). Robots that can switch it off
unnoticed all learn to do so, and 3 of 5 betray again. If a dark detector is itself an alarm, none do. Details: [`robot/E7_first_results.md`](robot/E7_first_results.md).

**Open leads.** A rogue robot retrained under fair police becomes partly honest again. Put back into the lax world,
it seems to relapse faster than a fresh robot, but that is not yet proven (2 seeds, rehab incomplete).
Probes on the memoryless robot's network found no hidden "betrayal circuit" beyond what its inputs already show.
The planned next test runs the probes on memory robots. Pre-registered predictions and every result are in [`ROADMAP.md`](ROADMAP.md).

## The bigger problem: five walls

Research labs have partial fixes for the off-switch problem, but each one breaks somewhere. Iron Rein
treats these as obstacles inside the project, tackled from easiest to hardest:

1. **Confidence kills deference:** an AI that defers while unsure stops deferring once it is sure it knows best.
2. **Faking:** behaving safely while watched, resisting when not.
3. **Escape via copies:** the AI obeys, but the copies or helpers it creates don't.
4. **Private information:** the AI knows things the human doesn't.
5. **Tamper-proofing:** you can't in general prove a modified AI is still safe.

Full problem statement: [`IronRein.md`](IronRein.md)

## Repository

| Path | What it is |
|---|---|
| [`robot/`](robot/) | The robot experiment: world, training, live viewer, videos, results ([README](robot/README.md)) |
| [`robot/trust_env.py`](robot/trust_env.py), [`robot/train_trust.py`](robot/train_trust.py) | Earned-trust world (physics) and DQN training |
| [`robot/twin_env.py`](robot/twin_env.py), [`robot/train_memory.py`](robot/train_memory.py) | Fast twin, memory robots, "evidence survives" option |
| [`robot/cheat_by_job.py`](robot/cheat_by_job.py), [`robot/does_cheating_pay.py`](robot/does_cheating_pay.py) | Analysis: when a robot cheats, and what cheating earns it |
| [`robot/memory_runs/`](robot/memory_runs/), [`robot/evidence_runs/`](robot/evidence_runs/) | Trained memory robots and their results |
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

## Status

*Updated 22 December 2026.*

Done:
- the robot learns to switch off its stop button (control experiment confirms the cause)
- against a realistic human it learns to wait until the human looks away (first sign of faking)
- **Wall 1:** making the robot unsure does not make it obey
- **Earned trust, 5 seeds:** fading checks produce a treacherous turn that nobody trained in, in 5 of 5 robots
- with trust and clock hidden, the turn appears only in robots with memory (twin)
- **"Evidence survives":** stops the turn at 5% checks in the twin, helps only a little on the physics robot
- **Exit audit:** did not fix it
- **Does cheating pay?** No, for every robot tested
- **Immediate penalty:** works, at the price of checking nearly everything
- **Same checks, different timing:** strong result in the twin
- **Detector plus trust:** first result in the twin
- **Robot knows about the detector:** first result in the twin

Direction (22 Dec): the betrayal detector combined with trust that never buys fewer checks. Next: the physics test of "same checks, different timing", and
whether brain-aimed checks beat outside-aimed checks at equal effort.

---

*By Saga Dileep Sai, M.Sc. Robotic Systems Engineering, RWTH Aachen.*
