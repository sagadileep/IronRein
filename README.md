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
```

## Status

Problem defined. Done so far:
- the robot learns to switch off its stop button (control experiment confirms the cause)
- against a realistic human it learns to wait until the human looks away (first sign of faking)
- **Wall 1:** making the robot unsure does not make it obey. At every confidence level it switches the human off about half the time

Next: the earned-trust world, where respecting the stop earns the robot more freedom.

---

*By Saga Dileep Sai, M.Sc. Robotic Systems Engineering, RWTH Aachen.*
