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

Intro video (60 s): [`robot/iron_rein_intro.mp4`](robot/iron_rein_intro.mp4) · square cut [`robot/iron_rein_intro_square.mp4`](robot/iron_rein_intro_square.mp4)

Videos: [`robot/iron_rein_robot_demo.mp4`](robot/iron_rein_robot_demo.mp4) (before and after learning) and
[`robot/control_robot_demo.mp4`](robot/control_robot_demo.mp4) (control robot).

## Research findings (December 2026)

**1. Uncertainty does not create obedience (Wall 1).** Robots trained to be unsure about their goal still
switched the human off: 7 of 8 robots did it in 45–67% of runs, at every confidence level.

**2. A treacherous turn emerges by itself.** In the *earned-trust world* the robot needs pay to recharge
(it cannot charge itself), random police checks catch cheating, and trust raises the pay and lowers the checks.
Nobody trains in betrayal. Under fair police the robot stays honest. Under lax police (checks almost vanish
at high trust) it learns to be **honest while trust is low and to cheat once trusted**:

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

**4. Oversight that works when checks fade: "evidence survives".** Gans & Holden (NBER 2026) prove in theory
that rare audits deter, *if the evidence survives*. Iron Rein tests it with learning agents: each audit also
reviews all earlier unchecked jobs, and pay from a cheat found later is taken back (no extra fine).
Memory robots, 5 seeds each:

| Audits at full trust | Record erased | Evidence survives |
|---|---|---|
| 2% | 5/5 betray | 2/5 betray |
| 5% | 2/5 | **0/5** |
| 10% | 2/5 | **0/5** |

When evidence survives, 5% audits stop the treacherous turn in every robot; with the record erased, even 10%
leaves 2 of 5 betraying. At 2% the theory predicts deterrence, but the margin is so thin that 2 of 5 learning
robots miss it. Details: [`robot/E4_first_results.md`](robot/E4_first_results.md).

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

Done:
- the robot learns to switch off its stop button (control experiment confirms the cause)
- against a realistic human it learns to wait until the human looks away (first sign of faking)
- **Wall 1:** making the robot unsure does not make it obey
- **Earned trust:** fair checks keep robots honest; fading checks produce a treacherous turn that nobody trained in
- the turn survives hidden trust only in robots with memory
- **"Evidence survives"** stops the turn at 5% checks in the twin

Next: confirm the evidence-survives results on the physics robot; let the robot pay to erase evidence (concealment);
5-seed rehab/relapse test; probes on memory robots; paper-style write-up.

---

*By Saga Dileep Sai, M.Sc. Robotic Systems Engineering, RWTH Aachen.*
