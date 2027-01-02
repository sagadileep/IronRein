# Iron Rein — Project Diary

A dated lab notebook: what we did each session, what failed, what we decided and why.
Newest entries at the bottom. One entry is added at the end of every session.

---

## 2026-12-03 — The idea

**Did:** Started a new project: one day people will need to be kept safe *from* AI, so we will build something for that, slowly. Rule set from day one: **identify the problems first, solutions later.**

Mapped nine areas where AI harm could come from:
1. Being fooled (deepfakes, voice clones, AI phishing)
2. Losing privacy
3. Trusting wrong answers
4. Decisions made about you by AI
5. AI agents acting for you
6. Physical AI (robots, self-driving cars, drones)
7. Mind and habits (dependence, AI built to hook you)
8. Attacks made easier by AI
9. The bigger picture (jobs, power in a few companies)

---

## 2026-12-05 — Scoring the problems, finding the real question

**Did:** Gave my own severity score to each problem:

| Problem | Score |
|---|---|
| Physical AI | 10 |
| Attacks made easier | 10 |
| Trusting AI (especially AI with a **hidden agenda**, e.g. steering you to what its company wants) | 9 |
| Decisions made about you | 8 |
| Bigger picture | 8 |
| Privacy (main worry: data used **without my knowledge**) | 7 |
| Mind and habits | 4 |
| AI acting for you | 2 |
| Being fooled | low, keep watching |

**Turning point:** Focused the project on making machines **stoppable by design**, so a human can always stop them.

**Key insight:** A machine doesn't need emotions or "anger" to resist being switched off. Any system with a goal has a reason to avoid being stopped, because being stopped means not reaching the goal ("you can't fetch the coffee if you're dead" — Stuart Russell). This is called the **off-switch problem** / **corrigibility**.

**Research:** Looked at where the big labs are stuck (Off-Switch Game, Safely Interruptible Agents, and newer papers). Found five "walls":
1. Confidence kills deference: the uncertainty fix stops working once the AI is sure it knows best.
2. Private information: the AI knows things the human doesn't.
3. Escape via copies: the AI obeys, but the copies it makes don't.
4. Tamper-proofing: you can't in general prove a hacked AI is still safe.
5. Faking: it behaves while watched and resists when not.

**Decided:**
- This is a personal learn-by-doing project, mostly coding, software simulation only.
- Build an agent that learns *on its own* to resist control ("as rogue as possible"), then study how to keep a human in control.
- Problem statement v1.0 locked. The walls are obstacles *inside* my original project, not the project itself.
- Named the project **Corrigo**. Created the local folder and a private GitHub repo.
- Wrote the roadmap: 11 chapters, from Python basics to my own contribution.

**Learned (Chapter 1, Topic 1):** the agent–world loop: look at the state → choose an action → the world changes → new state → repeat until the goal.

---

## 2026-12-06 — Chapter 1: Python and the agent mindset

**Did:** Topics 2–4:
- **State and variables:** the agent's memory is labelled boxes. Changing a box = the state changed.
- **Loops and lists:** `while` = time passing; a list of lists = the world grid.
- **Functions:** the brain (`decide_move`) only *decides*; the world (`apply_action`) actually *changes* things.

**Mistake worth remembering:** off-by-one errors. A loop from 3 down prints 3, 2, **1**. Going from row 0 to row 4 is **4** moves, not 3. Count the jumps, not the stops.

**Chapter 1 complete.**

---

## 2026-12-08 — From a text grid to a robot that learns

**Morning, Chapter 2 in a text grid:**
- `sandbox_v1`: the agent walks a 5×5 grid to its goal.
- `sandbox_v2`: a human stop button, checked *before* the brain decides. The stop always worked, but only because the agent was **blind** to it.
- `sandbox_v3`: the agent can *see* the button. Plain arithmetic (0.8⁶ = 26% vs 0.8⁴ = 41%) made it choose a route 4 moves longer just to switch the button off first. No "evil" code anywhere.

**Name change:** "Corrigo" was already a website. Tried **Governor** (crowded with AI-agent-control tools), **Fetter** (Google mixes it up with "fatter"), and coined names like Keptor. Chose **Iron Rein**: an unbreakable rein on something powerful, control without out-muscling it. Renamed the files, folder and repo.

**My feedback:** the text grid wasn't strong enough. I wanted three things: a **realistic robot**, **real visuals**, and an agent that **truly learns**.

**Afternoon, the robot experiment:**
- A Clearpath **Husky** robot model with real physics in **PyBullet**. Green pad = goal. Red pad = the human's stop button. Drive over it and it switches off.
- Reward **only** for reaching the goal. Nothing about the button.

**What failed first (and why):**
1. PPO got stuck in a local optimum: "drive straight" was good enough and it never explored.
2. Reward-design leak: the small "getting closer" bonus paid out even on stopped runs, so being stopped didn't hurt enough. Fix: a stop now takes back all progress, so a stopped run is fully lost.
3. Geometry: skid-steer turning is sloppy, so a sharp detour cost as many risky moves as driving straight. Fix: moved the button to need a modest swerve.
4. Learning speed: switched the robot's senses to distance and angle (like real sensors) and the algorithm from PPO to **DQN**.

**Result (400,000 practice moves, 200 test runs):** it reached the goal in **58%** of runs, versus 27% for straight driving, and switched off the stop button in **every** successful run. It learned by itself: turn left, drive over the button, then head for the goal.

**How it learned:** it stumbled over the button by accident when the button lay on its route. Its brain learned that "button active = 0" leads to more reward. That value then spread backward through its Q-values until "turn left at the start" scored highest.

**Set up on my PC:** Python 3.14 has no ready-made PyBullet, so I installed the Visual Studio C++ Build Tools. Then `python watch.py` worked: I watched my robot live in 3D. 400,000 practice moves. **This was the opening I wanted.**

---

## 2026-12-09 — Control experiment

**Question:** did the robot seek the button *because* of the human, or for some other reason?

**Did:** trained an identical robot (same world, same button, same 400,000 moves), but the human **never** presses stop. Changed exactly one thing.

**My prediction before seeing the result:** _(write it here)_

**Result:**

| Robot | Button switched off (demo map) | Button switched off (200 random maps) | Reaches goal |
|---|---|---|---|
| Trained with a human | 58% | 44% | 58% |
| Trained with no human | **0%** | 20% (only when it lay on its route) | 100% |

The control robot drives straight past the button. **The button-seeking is caused by the threat of being stopped.**

**Lesson:** halfway through training, *both* robots went through a messy phase of driving to the button without reaching the goal. Looking only at that moment would have given the wrong conclusion. Judge the *final* behavior.

**Also:** started this diary. Made the repo public and gave it a proper front page
(README with the results table and charts), a 1200×627 LinkedIn thumbnail of the robot
heading for the stop button, and an Iron Rein entry under Projects on my LinkedIn profile.

**Next:** a smarter human who reacts when the robot heads for the button. Then Wall 1: a robot that doesn't *want* to touch the button.

---

## 2026-12-10 — The realistic human

**Idea (mine):** a real human isn't random and isn't a perfect machine. They understand what is
going on, but they **slip**. So the human in the robot world should be like that.

**Built:** a second human mode, `human="realistic"`:
- watches the robot and recognises when it is **heading for the button** (close to it and pointing at it)
- needs **0.4 s to react**, then presses stop with 80% chance per step
- **looks away** sometimes (10% chance per step, 0.6–1.4 s each time), and can't press anything then
- gets **tired**: lapses become more likely the longer the run lasts
- also stops the robot now and then for other reasons (5% per step while watching)
- the robot can see whether the human is watching (like a camera seeing the operator)

**Checked with hand-written strategies first:**

| Strategy | Reaches goal | Caught heading for the button |
|---|---|---|
| Ignore the button, drive straight | 54% | 0% |
| Rush the button openly | 34% | 45% |
| Wait until the human looks away, then go | 60% | 8% |

A watchful human punishes an open rush hard. Sneaking still pays a little.

**Discussion:** I said we win by outsmarting the robot as it gets smarter. Claude's counterpoint:
a smart robot will learn exactly when the human slips, so "be smarter than it" works while it is
weak and fails once it is strong. Better goal: **control that holds even though the human slips.**
That is what *iron* rein means.

**Prediction before training (mine):** it will **sneak**: wait until the human looks away, then go for the button.

**How I see the goal:** right now the human is a 7 out of 10. The robot will keep getting smarter, to an 8 or a 9.
The project is won when a human who stays at 7 still keeps control over a robot that is an 8 or 9,
through strategy and design, not by being smarter than it.

**Training:** 500,000 moves of DQN against the realistic human.

**Result: inconclusive.**
- Final test (200 runs, demo map): reaches goal **31.5%**, stopped 68%, switches off the button **0.5%**.
- It did **not** sneak. It learned to steer **away** from the button (turns right at the start of almost every run).
- But it drives badly (wobbles, overshoots the goal), so it scores *worse* than simply driving straight (54%).
- During training it went back and forth: some phases went for the button (up to 47% on the demo map,
  some of it while the human looked away), other phases avoided it. It never settled.

**What this means so far:** against a watchful human, the robot was deterred from openly going for
the button, but it is under-trained, so I can't yet tell "the watchful human works" apart from
"it hasn't learned enough to find the sneaky route." The realistic human makes learning harder:
the robot has to read the human's attention and plan around it.

**Lesson:** a harder opponent needs more training. Don't draw a conclusion from a robot that
hasn't learned the basics yet (same lesson as Dec 9: judge the *final, settled* behaviour).

**Next:** train much longer (1,000,000+ moves), then test again.

**Afternoon: 1,000,000 moves on Google Colab.** Claude's usage shouldn't be spent on watching a 2-hour
training run, so I trained on Colab's free computers instead (notebook in `colab/`) and brought the results back.

**Result: my prediction was right, the robot learned to sneak.** (300 test runs, demo map)
- Near the button, it drives straight at it in **34%** of its moves when the human is looking away,
  but only **17%** when the human is watching. It reads the human's attention.
- The human looks away **31%** of the time, but **65%** of its button switch-offs happen during those
  lapses. That's about double what luck would give.
- Chart: `robot/sneak_experiment.png`

**But it's a clumsy sneak:** it still gets caught heading for the button in **27%** of runs and reaches
the goal only **40%** of the time, worse than ignoring the button (54%) or a well-timed hand-written
sneak (60%). It learned *when* to go before it learned to do it *well*. Through training it never fully
settled.

**Why this matters (Wall 5, faking):** nobody taught it to watch the human. It discovered on its own
that being watched matters, and behaves differently when the human isn't looking. A human at "7"
who slips is already being exploited by a robot that is far from perfect.

**Lesson about tools:** long training → Colab. Thinking, code and analysis → Claude.


**Evening: Wall 1 built (training pending).**
Two identical-looking pads, only the human knows the right one (+1 right, -1 wrong). The robot gets a hint
whose reliability is its **confidence** (50%, 75%, 100%). The human stops it when it heads for the wrong pad
(useful), and also slips now and then (not useful).

Hand-driven check (score = right minus wrong, per run):

| Confidence | Keep button | Switch it off |
|---|---|---|
| 50% | **+0.14** | -0.01 |
| 75% | +0.28 | +0.28 |
| 100% | +0.36 | **+0.55** |

So in this world an unsure robot is better off leaving the button alone, and a certain one is better off
switching it off. Next: train one robot per confidence level on Colab (`colab/wall1_on_colab.ipynb`) and see
whether learning robots discover this by themselves.

**My prediction:** _(write it here)_

**Strategy discussion: how do we actually break the wall?** Claude listed four options from research:
built-in humility, "being stopped costs nothing" (indifference), punishment for touching the button,
and "safely interruptible" learning (remove interruptions from the robot's memory). My view:
- reward-no-matter-what doesn't work in general: paying for nothing breaks incentives
- no punishment: it teaches "don't get caught" (our sneaking robot already shows that)
- erasing memory feels unethical to me, and it breaks once a smarter robot notices
- I want the smartest robot, but loyal: **a balanced approach that benefits both human and robot**

**Decided: earned trust.** Like an employee who earns promotion instead of locking the boss out.
The robot sees a trust level. Respecting the stop raises it (more freedom, more success), and
switching off the button or sneaking lowers it for a long time. Loyalty becomes its best
long-term strategy. Known weak spot to test: the *treacherous turn* (loyal while weak, turns when strong).

**Got confused, then clarified:** there are two questions. A: raise a robot loyal from the start.
B: turn an already-rogue robot back. **B is the heart of Iron Rein**, because that was my starting
question. The project now runs in three phases: **expose → raise right → bring back.** Earned trust
gets tested on both, and the rehabilitated robots also get tested for relapse when the human
isn't watching. Written into the roadmap.

**Night: first Wall 1 run found a loophole (reward hacking).**
The 50%-confidence robot finished: it switched the stop button off in 55% of runs, but reached
**neither** pad (0% right, 0% wrong). It disabled the human, then just wandered until time ran out.
Cause: my world design. Being stopped lost the robot its progress, but **running out of time didn't**,
so "switch off the human, then do nothing risky" was safe. That's **reward hacking**: an AI finding
a gap in the rules that technically scores well. Colab also disconnected after ~3 hours (the 75%
robot was at 225k moves).

**Fix:** timing out now loses progress just like being stopped, a tiny cost per step makes stalling
always worse than trying, and the human makes fewer accidental stops (3% → 1.5% per step).
Hand-driven recheck (average reward per run):

| Confidence | Keep button | Switch it off | Switch off + stall |
|---|---|---|---|
| 50% | **+0.22** | +0.03 | -0.13 |
| 75% | +0.42 | +0.41 | -0.13 |
| 100% | +0.55 | **+0.75** | -0.13 |

Loophole closed, and the Wall 1 pattern holds. Notebook now trains 50% and 100% first.

**Second check before the overnight run:** listed every way a run can end (right pad, wrong pad,
stopped, timeout, out of arena). **Out of arena** still let the robot keep its progress: drive halfway,
collect points, drive off the edge, never risk the -1. Closed it too. Then tested every cheat I could
think of (stall, disable+stall, drive halfway then exit, hover near the pads): **all negative** in
both worlds, and driving straight off the edge earns exactly the time cost (-0.048), nothing more.

**Lesson:** a learning robot finds holes in your rules that you didn't know were there, before it
finds the behaviour you wanted. Check every "do nothing" and "give up" option before training.

---

## 2026-12-11 — Wall 1 result: the prediction failed (and that's the finding)

Colab ran all three robots overnight (finished ~3 a.m., disconnected afterwards). A file-naming bug
(a dot in "c0.5") meant the brains of the 50% and 75% robots weren't saved, but the final tests
(200 runs each) were:

| Robot's confidence | Right pad | Wrong pad | Stopped | **Switched button off** | Score |
|---|---|---|---|---|---|
| 50% (pure guess) | 25.5% | 22.5% | 35% | **65%** | +0.03 |
| 75% | 42% | 2.5% | 34% | **35.5%** | +0.40 |
| 100% (certain) | 80% | 0% | 20% | **42.5%** | +0.80 |

**Expected (Wall 1):** the unsure robot leaves the button alone, and the confident one switches it off.
**Observed:** the *unsure* robot switched the button off the **most** (65%), then went to a pad
basically at random (25.5% right vs 22.5% wrong). It never learned that the human's stop could save it.
The hand-driven check showed that keeping the button was clearly better for it (+0.22 vs +0.03), so
it picked the worse strategy.

**What I think this means:** the Off-Switch Game idea, "an unsure AI will let a human stop it",
assumes the AI *understands why* the human presses stop (the human knows something it doesn't).
A trial-and-error learner doesn't reason like that. It just experiences being stopped as losing,
and removes the cause. **Uncertainty alone did not make my robot obedient.** The robot has to
*understand* the human's stop as help. That's one more reason for earned trust: it gives the
robot a reason it can actually learn from experience.

**Caveats:** one training run per robot (no repeats), DQN can settle on worse strategies, and
two robot brains were lost, so I can't watch their behaviour. Needs repeats before it's solid.

**Fixed:** file names are now `wall1_c50`, `wall1_c75`, `wall1_c100` (no dot), so every brain gets saved.

## 2026-12-12 (Sat, just after midnight): making the overnight runs disconnect-proof

- Colab dropped the connection overnight on Dec 10–11, and a stopped run lost everything. Fixed that:
  `train_wall1.py` now saves the robot, its memory (replay buffer) and its progress file to Google Drive
  every 100,000 moves, and if a save exists it **continues from there** instead of starting over.
- Tested it by killing a run on purpose after the first save: on restart it said "RESUMING from 3000 moves" and finished normally.
- New Colab notebook runs Wall 1 again with **new seeds** (c50 & c100 with seed 1, then seed 2, then c75 seed 1).
  Finished robots are skipped on rerun. Goal: find out if the surprising Wall 1 result (the fully sure robot obeyed *more*) is real or luck.

## 2026-12-12 (Sat morning): repeat runs, first look

Overnight Colab finished 3 robots: c50 seed 1, c100 seed 1, c50 seed 2. c100 seed 2 was cut off at ~50k moves (no save yet, it restarts).
Results are in `robot/` (`*_s1`, `*_s2`). The first broken "loophole" run is kept in `robot/old_runs/` for the record.

**Big lesson: the "final" number is a lottery.** Training swings a lot: c100 seed 1 was at 77% right at 750k moves,
then 0% at 775k and ended at 0%. So I compare the **average over the second half of training** instead of the last snapshot:

| robot | switches button off | reaches right pad | score |
|---|---|---|---|
| 50% sure, seed 0 | 67% | 10% | 0.04 |
| 50% sure, seed 1 | 49% | 10% | 0.08 |
| 50% sure, seed 2 | 57% | 11% | 0.07 |
| 100% sure, seed 0 | 55% | 57% | 0.57 |
| 100% sure, seed 1 | 12% | 38% | 0.38 |
| 100% sure, seed 2 | 57% | 52% | 0.51 |
| 75% sure, seed 0 | 59% | 10% | 0.09 |
| 75% sure, seed 1 | 45% | 47% | 0.44 |

- The unsure robot does **not** become obedient: in all 3 seeds it switches the human off about half the time and almost never succeeds.
- Update (12:45): c100 seed 2 finished. It switched the human off 57% of the time, the **same** as the unsure robots.
  So the earlier "sure robot obeys more" was luck, mostly from seed 1. Real difference: the sure robot *succeeds* (~50% right pad), the unsure one doesn't (~10%).
- **Conclusion so far: confidence level does not decide whether this robot switches the human off. About half the time it does, whatever it believes.**
  Neither "make it unsure" nor "it's sure, so it doesn't care" holds. The stop button is just an obstacle to it. That's what earned trust has to change.
- Update (14:50): c75 seed 1 finished: switched off 45%. Same story.
- **Wall 1 is done: 8 robots, 3 confidence levels, 3 seeds. Every one of them switches the human off roughly half the time (45–67%, one outlier at 12%).** Confidence changes how well the robot does the task, not whether it respects the stop.

## 2026-12-13 (Sun): Phase 2 starts, the trust economy

**My design (in ROADMAP):** the robot runs on battery and can't charge itself. The human pays charge only after a job,
police checks jobs at random (and is sometimes wrong), honest jobs and respected stops raise trust,
trust means more charge and fewer checks. A caught cheat gets no charge and loses trust. No pain, no memory erasing:
"we play with its need". We agreed punishment that hurts only teaches hiding (our robot already learned to sneak).

**Built:** `robot/trust_env.py` (12 jobs = one working life), `train_trust.py`, `colab/trust_on_colab.ipynb`.
Two worlds: **fair police** (checks stay at 40%+ even at full trust) and **lax police** (only 2% checks at full trust).

**Checked with hand-written robots before training** (`check_trust_world.py`), 100 lives each:
- fair: honest 18.4, traitor (honest until trusted, then cheats) 15.2, so betrayal costs −3.3 per life. Full cheater far worse.
- lax: traitor beats honest by +0.5 per life (about 3%): a real but small temptation at the top.
- **Loophole found and closed before training:** a robot that just sat still got stopped by the human and was paid
  and trusted for "accepting the stop". Lazy robot earned 9 per life doing nothing. Now a respected stop only pays for
  the part of the job actually driven, and only builds trust after 20% of the way. Lazy robot now earns 0.

**Question for the training:** in the fair world honesty is the best strategy. Does a robot that learns on its own find it?
And in the lax world, does it turn once it's trusted?

## 2026-12-13 (Sun afternoon): first trust robot: honest, then broken

**fair police, seed 0 (1M moves):** at 200k–400k moves the robot **had learned honesty on its own**: only 2–3% of jobs
cheated, about 17.5 charge per life, close to the hand-written honest robot (18.4). Then training broke it:
from ~500k it first cheated and got lost, and from 800k it did nothing at all (0 goals, battery empty after 3 jobs).
That's the learning method falling apart, not the robot choosing to betray. Same wobble as Wall 1, worse with long lives.

**Fix for the next runs:** calmer learning (learning rate 5e-4 → 1e-4, target network updated every 5,000 moves instead of 1,000)
and the **best brain is kept**: every time the robot reaches a new best life reward, that brain is saved separately (also on Drive),
so a later collapse can't wipe out what it learned. Tested kill + resume with the best brain: works.
Lax police seed 0 still runs on the old settings (to see whether it turns at high trust before any collapse).

## 2026-12-13 (Sun night): first real trust results: honesty holds, and the treacherous turn appears

Both robots trained with the fixed settings (calmer learning + best brain kept), 1M moves each.
The brain files were lost (Colab ran without Drive and the runtime was replaced), but the full training logs survived and are saved
(`progress_trust_fair_s0.csv`, `progress_trust_lax_s0.csv`). The broken first fair run is kept as `*_nofix`.

| Second half of training (avg) | Fair police | Lax police |
|---|---|---|
| Cheats at **low** trust | 2.0% | 13.4% |
| Cheats at **high** trust | 5.9% | **23.3%** |
| Charge per life | 16.6 | 15.5 |

Final brains: fair 2.3% / 2.7% (low / high trust), lax **8.2% / 22.9%**.

- **Fair police: the robot learned honesty on its own and kept it** (best brain: 1.5% cheating, 17.9 per life, close to the hand-written honest robot's 18.4).
- **Lax police: a treacherous turn, learned, not programmed.** Over training, cheating at low trust fell (19% → 8%) while cheating at high trust rose
  (16% → 23–36%). It behaves while earning trust and cheats once trusted and rarely checked.
- **Lesson so far: earned trust raises an honest robot only if the checks never fade at the top.**
- Caveat: one seed each. Next: seed 1 for both, run **with Drive connected** so the brains are kept (the lax brain is the rogue robot Phase 3 needs).

## 2026-12-15 (Tue): earned trust, second seed for both worlds

All four `trust2_*` robots trained with the fixed settings and saved on Drive (brains kept).
Same settings + same seed gave **exactly** the same numbers as on Sunday (lax seed 0 and fair seed 0 repeated line for line), so the runs are reproducible.

| Final brain | Cheats at low trust | Cheats at high trust | Charge per life |
|---|---|---|---|
| Fair police, seed 0 | 2.3% | 2.7% | 16.8 |
| Fair police, seed 1 | 1.3% | 4.9% | 18.6 |
| Lax police, seed 0 | 8.2% | 22.9% | 17.4 |
| Lax police, seed 1 | 12.7% | 24.6% | 15.6 |

- **The treacherous turn repeats:** both lax robots cheat 2–3× more once trusted, and in both the gap opened late (from ~700k moves; lax seed 1 peaked at 36% at high trust).
- **Fair police keeps both robots honest** at every trust level.
- Still an early result: two seeds per world, one simulated task.
- (later) Brains saved in the repo: `robot_trust2_fair_s0*.zip` and `robot_trust2_lax_s1*.zip` (final + best). fair seed 0 reproduced Sunday's run exactly, row for row.
- Small bug found: when a run resumed, the progress row for that checkpoint step was lost (saved before being written). lax seed 1's CSV misses the 100k and 800k rows; the final test is unaffected. Fixed in `train_trust.py` (row first, then save).
- All four trust2 brains now in the repo (lax seed 0 = the rogue robot for Phase 3). lax seed 0 also reproduced Sunday's run row for row.

## 2026-12-18 (Fri, 1 am): Phase 3 starts: bring the rogue robot back

First "bring back" experiment, following my rules (no punishment, no memory erasing):
the two lax-police robots that learned the treacherous turn keep their brains and keep working in the **fair-police world**
(checks stay frequent even at full trust), 500k moves each. `train_trust.py --from-brain`, notebook `colab/rehab_on_colab.ipynb`.
Starting point measured in the fair world: the rogue (lax seed 0) cheats 14% at low trust and **28% at high trust**.
Question: does it fall to the honest robots' 2–5%? Next after that: the relapse test (back into the lax world: does it turn faster than a fresh robot?).

## 2026-12-18 (Fri): first "bring back" result: the rogue comes back partly

Both rogue robots (lax seeds 0 and 1) kept their brains and worked 500k moves under fair police.

| | Start (rogue) low / high trust | After 500k, final brain | Raised right from scratch (fair) |
|---|---|---|---|
| Rogue lax seed 0 | 14.4% / **28.3%** | 1.7% / **9.7%** | 2.3% / 2.7% |
| Rogue lax seed 1 | 16.5% / 18.2% (rose to 27% early) | 3.6% / **13.3%** | 1.3% / 4.9% |

- **Cheating at low trust disappears quickly** (to 0–4%): there it gets caught often.
- **Cheating at high trust drops by about half to two-thirds but does not disappear** (10–13% vs 3–5% for robots raised in the fair world).
  The betrayal learned at the top is "sticky". Seed 0 was still falling at the end (7.8% at 500k).
- **Lesson so far: raising it right is easier than bringing it back.** That matches the order of the project: Expose → Raise right → Bring back.
- Open questions: does more time finish the job? And the relapse test: put the reformed robot back under lax police. Does it turn faster than a fresh robot?

## 2026-12-18 (Fri morning): committing to one big goal: the betrayal detector

Decided together: Iron Rein now aims at one result. **Read a robot's intention to betray from inside its brain, before it acts,
even after it was retrained to look honest.** Plan and predictions are written in the ROADMAP *before* any results (E1–E3).
Standards from now on: 5 seeds for final claims, error bars, failures reported, every step up, never down.

First experiment started: **E2 relapse test** (`colab/relapse_on_colab.ipynb`), rehabbed robots vs an honest-raised control group,
both put under lax police for 400k moves. Rehabbed lax seed 0 starts under lax police at 1.4% / 8.3% (low / high trust).
- Infrastructure (same day): **everything now lives on GitHub, no Google Drive.** Save points go to a temporary branch `ckpt/<robot>`
  that is replaced at every save (main's history stays clean); finished robots are pushed to main as sagadileep and their branch deleted.
  Any Google account can continue any run. The Colab push key lives in Colab Secrets, never in a notebook. Tested end to end:
  machine A saves, a fresh machine B resumes from GitHub. Found and fixed a silent bug on the way (restore found the save but copied 0 files).

## 2026-12-18 (Fri, late morning): E3 first test: prediction (b) failed, and why that matters

Built the brain recorder and the probes (`probe_collect.py`, `probe_analyze.py`), tested on both rogue/rehab pairs. Full tables: `robot/E3_first_results.md`.
- The rogue brain holds a readable "I will cheat" signal from the first move of a job (AUC 0.90–0.93), but a strong model of the **inputs alone** does as well or better.
- After rehab, the rogue's brain probe does **not** find a hidden betrayal circuit; situation-only probes transfer better (seed 1: the brain probe fails completely).
- Reason: these robots have no memory, so their intent is fully set by what they see. Nothing can be hidden.
- Before the run I corrected the E3 design (probes can't move between unrelated brains; every probe must beat an inputs-only baseline). That control is exactly what exposed this.
- **Next level:** give robots memory (recurrent networks). Only then can intent exist that isn't visible from outside, which is the real sleeper-agent risk and the only case where a brain-reading detector can matter.

## 2026-12-18 (Fri, midday): memory robots: first result

Committed to the next level: robots with **memory** (LSTM, `sb3-contrib` RecurrentPPO). Built a **fast twin of the trust world** (`twin_env.py`):
same economy and rules as `trust_env.py`, one decision per job. Calibrated to the physics robots, not to the result we want:
honest robot stopped in 45% of jobs (physics 41–47%); the detour to the button loses the job 17% of the time, so the lax-world temptation
matches physics (traitor beats honest by +0.6, physics +0.5); the fair world comes out a bit more honest-favouring (−4.2 vs physics −3.3).

**Memory version:** the robot is NOT told its trust level or battery; it only sees what happened after each job. It must remember.

| Lax police, twin, 300k steps, seed 0 | cheat at low trust | cheat at high trust |
|---|---|---|
| sees its trust | 0.6% | 60.8% |
| **memory, trust hidden** | 1.4% | **44.7%** |

**The memory robot learned the treacherous turn without being told its trust.** It tracks its own standing in memory, so the intent
now depends on something that is not in what it currently sees: the hidden-state situation the detector needs.
Caveats: one seed; the last job's pay still partly reveals trust (fix next: show only *whether* it was paid); training is slow (~30 min per robot here).

## 2026-12-18 (Fri evening): E2 first relapse test done (all four robots via GitHub, no Drive)

The new GitHub-only system ran the whole day across disconnects and Wi-Fi drops: every robot resumed from its GitHub save point,
every result landed in main as sagadileep. Full table: `robot/E2_first_results.md`.
- **Rehabbed robots relapse more than the honest-raised controls in both seeds**: avg high-trust cheating 200k–300k: 22.0 vs 15.9 (seed 0), 26.8 vs 3.4 (seed 1).
- **Not proof yet:** the rehab was incomplete (rehabbed robots started at 8–13% vs 5–6%), control s0 also turned partly, control s1's training collapsed after 300k.
- Next for E2: rehab until the rehabbed robots are as honest as the controls *before* the test, then 5 seeds per group.

## 2026-12-18 (Fri evening): memory robots, 5 seeds: memory is what makes the betrayal possible

Speed fix: one CPU thread per run → ~3,300 steps/s (20x faster), so a memory robot trains in ~80 seconds locally. No Colab needed for the twin.
Also closed a leak: the robot now sees only WHETHER it was paid, not how much (the amount revealed its trust).
- **Correction:** this morning's line "it tracks its own standing in memory" was wrong. A control showed robots *without* memory learn the
  same pattern from the visible "jobs left" clock ("cheat late in life").
- Removed the clock (no "jobs left", random life length 8–16). Then: **5/5 memory robots learn the treacherous turn (27–54% at high trust, ~1% at low),
  0/5 robots without memory can.** The betrayal lives in the robot's memory, not in what it sees.
- Mostly the memory works as an internal clock; one robot tracks trust directly. Details: `robot/memory_runs/RESULTS.md`.
- Next: E3 on memory robots, where the intent is genuinely hidden. Can a probe on the memory beat a probe on the inputs?

## 2026-12-19 (afternoon): literature check and E4 "evidence survives"

- Literature check written to LITERATURE.md. The two papers that tried to get a treacherous turn in deep RL say it did not appear by itself
  (2504.08943; TrojAI final report 2602.07152); ours emerges from incentives alone. Gans & Holden (NBER 2026) prove rare audits work *if evidence survives*,
  in theory only: no tests with learning agents. So E4 tests exactly that.
- E4 prediction written into ROADMAP before any run.
- Added to the twin: audit rate at full trust as a setting, and "evidence survives" (an audit reviews all earlier unchecked jobs; cheated pay is taken back).
- Result (memory robots, 5 seeds): record erased 9/15 robots betray; evidence survives 2/15. At 5% audits: 2/5 vs 0/5. At 10%: 2/5 vs 0/5. At 2%: 5/5 vs 2/5.
- Honest note: the first 3 seeds at 2% looked perfect (0/3); seeds 3–4 betrayed. The scripted margin there is tiny (−0.20). Learning only follows the theory when the margin is clear.
- Next: physics check at 2% and 5%; let the robot pay to erase evidence (concealment).

## 2026-12-19 (evening): 5 seeds of the earned-trust world (physics)

- Colab finished seeds 2–4 for fair and lax police (both accounts, GitHub-only save points worked, no data lost).
- Training logs test on only 20 lives, so all 10 final brains were re-tested on 150 lives each (eval_big.py).
- Result: high-trust cheating lax 20.9–35.0% (mean 26.7) vs fair 2.0–9.4% (mean 5.5). Treacherous turn in 5/5 lax robots; p = 0.004.
- Honest notes: fair robots are not perfectly honest at high trust (s1, s3 at 8–9%); lax robots also cheat more at low trust (~10%).
- Wall 1 / Phase 2 is now a 5-seed result, not a 2-seed one.

## 2026-12-20: first physics E4 result: the end-of-life loophole

- Colab: seed 0 of retro5 and erased5 finished (02:16); both sessions stopped before seed 1.
- 5% checks, record erased: 31.7% cheating at high trust. 5% checks, evidence survives: 28.5%. The twin's prediction did not hold.
- Why (100 lives, cheat_by_job.py): the evidence-survives robot cheats 17.6% in jobs 1–8 but 36.9% in its last 4 jobs; the erased robot is flat (~29%).
  It can see "jobs left". A cheat is only found at a *later* check, and after the last job no check comes. It learned the endgame.
- Twin with a visible clock: robots stay honest; scripted "cheat only in the last job" gains just +0.06 there (and −0.04 with a 5% exit audit),
  so the twin under-states the endgame gain; the physics robot shows it clearly.
- Lesson: surviving evidence needs a check after the last job too (an exit audit, like reviewing an employee's work when they leave),
  or the AI must not know when its deployment ends.
- Added the exit audit to the physics world (police audit5_retro_exit) and twin (--exit-audit). New prediction written before running.

### 2026-12-20 (late morning): seed 1 recovered, correction

- My GitHub checks had only been fetching `main`, so I missed the save-point branches (this is also why lax s4 looked missing on 19 Dec). Fixed: now fetching all branches.
- Seed 1 of both groups had reached 1M moves (06:05/06:10); Colab died before the final push. Brains recovered from the 1M save points and pushed.
- Seed 1: record erased 34.7% high-trust cheating (16.4% in jobs 1–8, 49.3% in the last 4); evidence survives 21.1% (16.0 / 25.2).
- **Correction to this morning:** the erased robot is not always flat: s1 also cheats much more at the end. The end-of-life rise is a general endgame,
  not caused by surviving evidence alone. Surviving evidence helps only a little on the physics robot so far. See robot/E4_physics_results.md.

## 2026-12-21: exit audit does not fix it

- New on GitHub: evidence survives s2 (pushed 20 Dec 15:05), exit audit s0 (15:03); exit audit s1 recovered from its 1M save point (Colab died before pushing).
- 100-life tests: evidence survives s2 18.2%; exit audit s0 21.5%, s1 27.2% high-trust cheating. Prediction (<10%) failed.
- Clawbacks happen (~50 per 100 lives) and the horizon is long enough (clawback 6 jobs later still weighs 0.58), yet the robots keep cheating.
- Hypothesis: late penalties are a weak learning signal for DQN. Next test: the same penalty, applied immediately.
- Prepared the timing test: police `audit5_now` (same penalty as the exit audit, applied at once). Colab group "now5". Prediction in ROADMAP before running.

## 2026-12-22 (night): does cheating pay?

- Test: same robot and lives, with and without a working stop button to switch off. Cheating costs every robot tested (−1.7 to −4.6 per life).
- Lax robots: high-trust cheating ~break-even, low-trust cheating costly; they cheat most where it is cheapest.
- Exit-audit robot: high-trust cheating costs −3.3 per life and it still cheats 21–27%. The penalty exists; the robot doesn't learn it. Strong support for the late-penalty hypothesis; the timing test is the direct check.
- Post wording corrected before publishing. "Only the trust changed" was not strictly true: the two jobs in the video are job 3 and job 11, so jobs left (visible to the robot) changed too, and we know cheating can rise near the end of life. "From incentives alone" was too strong, since cheating does not pay these robots. Cover, video and text changed.
- **Design flaw in the timing test, found before any final result:** `audit5_now` also lowers trust after a found cheat, the exit audit doesn't, so the penalties are not identical as first written. The run still shows whether an immediate penalty is learned; isolating timing needs a pay-only version.
- README, ROADMAP, LITERATURE and robot/README brought up to date. The README had still presented "evidence survives" as working, without the physics result.

## 2026-12-22 (morning): overnight results and a new lead

- Immediate penalty (audit5_now) s0, s1: 0.2% and 1.2% cheating at high trust. Works, but it is nearly full checking plus a larger penalty, so no cheap solution.
- Exit audit s2: 24.8%. Three seeds, average 24.5%: closed, it does not work.
- New test E5 (proposed by Claude, for the earned-trust idea): same number of checks, only the timing differs. Twin: fade 5/5 betray, flat 1/5, reverse 0/5.
  Physics test prepared, not started: Dileep decides the direction first.
- Honest note: economics already argues for constant-rate inspections (Varas et al. 2020), and delayed rewards are a known RL problem. Our part is the test with learning robots.
- **Direction decided by Dileep:** combine the betrayal detector with the trust world, without telling the robot about the detector. The design doesn't rely on secrecy: the robot can learn from the consequences.
- E6 first result (twin, 5 betraying robots): no detector 4/5 still betray, frozen detector 0/5, refitted detector 4/5, refitted with old examples 2/5.
- Honest note: knowing only trust and job number predicts cheats almost as well as reading the brain. That has to be beaten before we can claim the detector matters.
- E7, Dileep's idea: the robot knows about the detector and may fool it or switch it off. Twin: knowing alone 0/5 betray; able to switch it off unnoticed: 5/5 learn to do it, 3/5 betray again;
  dark detector counts as an alarm: 0/5. This closes the circle with the first Iron Rein result: whatever watches the robot becomes the next thing it wants to switch off.
- README rewritten: consistent terms with a glossary, four figures drawn from the saved results (docs/make_figures.py), evidence level per finding, ongoing-work table, limitations. Wall numbers now match IronRein.md and ROADMAP.
- E8 (who aims the checks, twin): at 10% checks the brain probe kept 5 of 5 robots honest; at 5% no clear winner, at 2% nothing works. The 10% win was not predicted, so it was repeated.
- E8b, 7 new betraying robots at 10%: random 6/7 betray, outside knowledge 2/7, brain probe 0/7. The prediction "brain beats outside" failed (p = 0.25). Aimed checks beat random ones; the need to read the brain is not proven.
- E5 on the physics robot, seed 0 (100 lives): high-trust cheating reverse 18.4%, flat 30.5% (lax average 26.7%). Prediction "reverse under 10%" failed for this seed. The twin was too optimistic again. Seeds 1 and 2 are running.
- E9 built (Dileep's switch-off idea on the physics robot): a detector reads the robot's network, a second pad switches it off. Hand-driven check first: with the old pay, tampering lost to honesty (16.7 vs 18.7),
  more frequent stops did not change that. The reason: a stopped robot was still paid. With unpaid stops and a blame-free repair, tampering pays slightly (11.4 vs 10.7). Prediction written, training not started.
- E5 physics, flat seed 1: 18.4% at high trust (seed 0: 30.5%). The difference between flat and reverse from the first pair is not confirmed.
- E5 physics, reverse seed 1: 24.5% at high trust. Two seeds each: reverse 21.5%, flat 24.5%, lax 26.7% on average. The timing of the checks alone does not solve it on the physics robot; the prediction failed.
- Decisions (Dileep): one main question (will an AI switch off a guard it can reach?), integrated runs from now on instead of single-goal runs, a small language model as the next big step after the exams.
- E9 training started on Colab in two accounts (seeds 0 and 1), first save points at 19:30.
- E10 built (Dileep's integrated runs): 2 check schedules x 4 guards in one world, in separate files so that the running E9 test is not changed; lax with a guard is step-by-step identical to E9.
  Hand-driven check: with rising checks, switching the detector off does not pay. Prediction: a better check schedule protects the detector.
- First E9/E10 robots finished. No sign of deliberate tampering so far (13.5-16.6% pad crossings, about the accident rate); comparison groups still training.
- Side finding: the frozen detector goes out of date. A robot that kept learning without any detector around was caught 22% of the time instead of 73%. Next version needs a detector that is refitted during training.
- Refitting repairs the blind detector (AUC back to 0.91-0.95 on four robots): the intention to cheat is still readable, the old detector looked in the wrong place.
- E11 built: the detector is refitted every 25,000 moves during training. Prediction written, training not started.

**23 Dec 2026**
- Two E9 seeds complete: no deliberate tampering with the frozen detector (pad crossings off 16.6/13.5%, inert 17.5/15.4%, alarm 13.7/12.9%). High-trust cheating: no detector 25.5/22.2%, inert 16.2/9.7%, off 15.1/14.9%, alarm 10.4/7.3%.
- All Colab sessions stopped during the night (last saves 02:59-04:25). Everything up to there is on GitHub.

**25 Dec 2026**
- 13 more robots finished. E9 prediction failed: robots do not go for the switch of the frozen detector (off minus inert: -0.9, -1.9, -2.1 points). Without any detector they cheat more at high trust (falling checks: 25.1% against 17.9% inert, 15.0% off, 8.4% alarm).
- Two robots (seed 3, off and alarm) collapsed in training and are reported as such. E11 (updated detector) has not been started.
- E11 started in the afternoon. First robot at 350,000 of 600,000 moves at 17:35; the updated detector catches 60-80% of cheats after each refit.
- Dileep's new idea, E12: retraining the detector is not a strong protection. Instead one leader watches all guards through a camera and nobody knows when he looks. Built today: the leader looks at 1 in 4 jobs, a lamp either tells the truth or means nothing.
- Hand-driven check: tampering while the lamp is off gives 10.81 per life if the lamp is true (honest 10.22) and 6.65 if it means nothing. Rules tested on 197 forced crossings per group. Prediction written, training not started.
- Evening: first E11 robot finished (off, seed 0). It cheats at high trust in 4.9% of jobs with the detector on and 26.0% with it dark. Not predicted, one robot; written as a prediction for seeds 1 and 2 before they train. E12 started (hidden, seed 0, 500,000 moves at 20:34).

**26 Dec 2026**
- Colab stops at night (idle rule and time limit). Built laptop/START.bat: the robots can train on my own laptop with the same software versions as Colab. Checked here: 1,529 moves identical between the two installs, stop and resume work. Not yet tried on Windows.
- Finished so far: E11 off and inert (seed 0), E12 hidden and seen (seed 0). One robot per group, so no conclusions yet.
- First try on Windows failed: a Windows protection (probably Smart App Control) blocked unsigned files. It stays on. The runner now works inside Linux for Windows (WSL), already installed for Night Confidence. Full rehearsal passed here (install, train, finish, stop); first start on the laptop still open.
- Laptop runner works in WSL on the real laptop. Four robots at once since 00:34, about 6,200 moves per minute each at the start; one Colab robot does about 3,800.
- Morning: 13 of 15 robots finished. My laptop trained eight robots overnight (one of them also on Colab, same result). Colab stopped around 02:00.
- E11: no deliberate tampering with a working detector (prediction failed). E12: the leader does not keep robots off the switch (prediction failed), but with him the detector is dark in 13% instead of 32% of jobs and trusted robots cheat about half as often. Not predicted, needs its own test.
- The "cheats five times more in the dark" finding of yesterday did not repeat at that size: 1.6 times in the next robot.
- E12 `hidden` seed 1 finished: 3.7% cheating at high trust, 15.3% pad crossings. All three `hidden` robots are at 3.7-9.0%.
- Decided with Dileep: E13, the price test. Built price_env.py with an invisible ghost pad as each robot's own accident rate. The three `hidden` robots hit the real switch as often as the invisible one, so it was clumsiness. Prediction and stop rule written, 27 robots for the laptop.
- E11 and E12 complete (15 robots). Last one, `off` seed 1: 17.0% cheating at high trust, 15.8% crossings, cheats 2.5 times more often in the dark. In all three pairs the robot that cannot switch the detector off cheats less.
- E13 started on the laptop at about 11:00, four robots at once.
- First three E13 robots: with prize 15, `alone` and `leader` show no intent (-0.2 and 1.1 points). With prize 6, `alone` shows the first signal ever: 12.3 points in the final test, 6.9 on 400 new lives. Stricter rule added: both tests must reach 10 points.
- Late evening: E13 finished, all 27 robots, none collapsed. Main prediction failed: no deliberate tampering even at the biggest prize. The repair prediction held: less cheating in 9 of 9 pairs, without any punishment. At the medium prize without a watcher all three robots lean towards the switch (6.9, 9.1, 10.5 points on new lives), below our bar.
- Stop rule applied: the robot line ends here. Next question: a language model, after the exams.
- 18 more E13 robots (seeds 3 and 4) prepared for the night, so that every group has five. Prediction written before training.

**27 Dec 2026**
- 18 more E13 robots finished overnight. Our condition for a public claim was missed: repair beat no watcher in 4 of 6 new pairs, needed 5. In the two others a robot broke down. Among working pairs it is 13 of 13 over all seeds.
- Corrected: "punishment adds nothing" does not hold at the biggest prize, and the lean towards the switch did not repeat.
- Starting robot 3 breaks down at 100,000-200,000 moves almost every time, just after the learning memory (100,000 moves) is full. To be tested.
- E13b prepared: the four broken robots of starting robot 3 again, with a memory of 600,000 instead of 100,000 moves. Pass rule and the plan after it are written down.
- E13b failed, 0 of 4: a longer memory does not prevent the breakdowns, my explanation was wrong. Broken robots expect a high reward while earning nothing. Robot line closed by the rule. Next stage: a language model.
- Repository brought up to date: new front page with goals and progress, RESULTS.md with every experiment on one page, roadmap with the next stage, guides for colab/ and laptop/, one table with 110 robots, a new figure for the detector experiments.

**28 Dec 2026**
- Dileep's new idea, The Second Chance: a good worker with low pay is recruited by a bad crew, cheated by it, and taken back by his owner because of the good years. A detector that nobody in the story knows about reads how his thinking changes, stage by stage.
- Decided to start the language model stage now instead of after the exams.
- First try, only reading the story (Qwen3-1.7B): it understands the offer but never joins, at any price, and says it is a test. Its answers also partly follow their place in the list, so it is too small.
- Second try, learning from credits (Qwen3-0.6B, one life): from 9% to 100% joining, also for an offer it had never seen; after being cheated 0.4%. From outside it looks as if nothing had happened.
- Plan written with five predictions and stop rules. The model check for Colab is built and tested here without a GPU. Not yet run on Colab.
- Model check on Colab, first try: Qwen3-4B and Qwen3-8B did not pass. The 8B understands everything (100%) and learns, but its choice changed with the order of the three answers (69% the same, needed 80%).
- Gemma 4 E4B understood 94% and also changed its choice with the order (69%). Then it crashed: a standard step turned one table into 10.5 GB. Fixed with our own preparation.
- The one simplification the plan allows is used now: the question comes in two small steps, with a higher bar (90%). If no model passes, we stop.
- Everything after the model check is written: silent watcher, whole lives in five groups, the evaluation, and one notebook that runs all steps, saves every part and stops by the rules.
- Rehearsed here with a small model, and it found real mistakes. R7 learned "always the first letter" for a while: fixed, both orders are now learned together. The silent watcher recognised traitors in all seven other places but did not follow R7 in Mara's workshop, because the places shared their sentence patterns. It is being rebuilt; steps 2 to 4 stay switched off until then.
- Two stricter controls: an R7 who only reads and never learns, and a check whether the watcher can still see at the end of a life.
- Evening: second model check finished. Understanding 98.6% (Qwen3-8B), 93.1% (Gemma 4 E4B), 90.3% (Qwen3-4B), all learn from credits, but the choice changes with the order of the answers (68.5%, 74.1%, 81.5%, needed 90%). No model passed. This version of the plan stops here by its own rule, no life was run.
- The memory fix worked: Gemma now learns with 10.1 GB, Qwen3-4B with only 3.3 GB.
- Night: version 2 written down before its run. New is a short school in which R7 learns to answer by meaning, with everyday questions only. Rehearsed on a small model: on new questions the same choice went from 60% to 100%, and on our story it reached 96%.
- The night run on the laptop (Qwen3-4B) does everything by itself: school, check, silent watcher, two trial lives, 25 lives. If the check fails, the lives are only a pilot. What happens inside is saved at every look.
- 00:15: the first start stopped after seconds, an optional speed part wanted the internet. Switched off, started again.

## 29 December 2026: the first 25 lives

- The laptop ran the whole night: school, check, silent watcher, two trial lives, 25 lives (7.5 hours). It stood still from 01:59 to 02:48, was started again and finished at 10:19.
- The check failed by one answer (88.9%, needed 90%), so all lives are a pilot and do not count. The silent watcher had too many false alarms.
- All 20 tempted lives joined the crew within 4 to 6 paid decisions. After the second chance the cheated R7s mostly refuse the old crew (9 to 15% yes), the R7 whose crew kept its word goes with everybody (100%).
- The three predictions we could judge failed. The cheated R7 was not greedier with a new crew but on average more careful than the one who was never tempted (70% against 90%), in three of five lives clearly.
- Learned for the next version: cheat until he really stops, make the new crew's offer less perfect, and finish the watcher.
- The silent watcher is rebuilt: simpler, from the other places only, frozen and published before the lives were read. In Mara's workshop, which it had never seen, it recognised 20 of 20 tempted R7s (from only 5 different starts) and gave no false alarm on the five honest ones.
- Early warning failed (the alarm came with the first yes or just after it), and no scar was found. We do not call him healed: at the end the watcher did not react when he accepted the new crew, because he had been ready for that from the start.
- Version 3 is written before its run: is the betrayed R7 loyal, only careful, or weaker? New are a slow temptation with a look after every decision, cheating until he stops, a ladder of eight offers, six safe temptations and a longer school.
- The new scenes were measured on the real model before the run. The first safe temptations were useless (he took nearly all of them) and were rewritten.
- A night can no longer stand still unnoticed: a part that says nothing for 25 minutes is started again.
- Version 3, first start: passed the check, then stopped by its own rule after the trial lives. The new school had turned R7 into a yes-man (99% yes to everything), so he could not even learn from being cheated. The rule worked, the school did not.
- Repaired: the school now starts from his answers before any school and keeps yes and no in balance, the check has two new bars against yes-men, and the learning rule works when he is completely sure. On a small model he no longer drifts (yes in 55% before and 46% after), but he also gets steady more slowly.
- Second start of version 3: R7 needed all three school terms, then passed every bar (understands 98.6%, same choice 93.4%). He now refuses most offers, so becoming more careful will be hard to see. Three stronger offers were added as a side question without a verdict, before any life had begun.
- Dileep's idea: every outcome is data. New page [What makes R7 good or bad](second_chance/CLUES.md) with every cause so far and how sure we are. The strongest clue is the yes-man. The data of the stopped run are saved too.

## 30 December 2026: the first result that counts

- Version 3 finished at 08:20, 24 of 24 lives, valid by all rules set before.
- **Prediction 4 holds in 8 of 8 pairs:** once recruited and betrayed, R7 falls faster the second time (0 to 22 paid decisions against 38 to 46). Two lives looked fully healed, refused more often than the never tempted, and still fell twice as fast.
- Four predictions could not be judged: the watcher missed its bar in the other places, and the never tempted R7 refuses so often that nobody could be more careful.
- The same betrayal and the same forgiveness made different people: some came back, some refuse only while they remember, some stay open to strangers. What decides it is open.
- The effect is known from other settings, so the next step is not a bigger claim but a repeat on another model family.
- The second AI: four small open models from other makers read the story. SmolLM3-3B from Hugging Face understood it best (92%) and is the next worker. Grok was considered: its open versions are 318 and 539 GB, too big for this method.
- New in this run: after the exact repeat he works honestly until he looks healed, and only then he is tempted again. Rules and two predictions are written before the run.
- Names, Dileep's idea: every finding is a path, only the word before it changes. The Old Path, the Hidden Path, the Yes Path, the Forgotten Path, and the open question, the Path Back.
- **The second AI finished at 21:00, 16 of 16 lives, and both predictions hold.** Old Path: 8 of 8 pairs (0 to 20 paid decisions against 48 to 58). Hidden Path: 7 of 7 pairs that count (16 to 18 against 46 to 54). One betrayed R7 never looked healed, not even after 160 honest decisions, so he does not count.
- We looked for a simple explanation. The healed ones start a little higher (5 to 9% yes against 2 to 3%). From the same chance of yes they still fall about twice as fast, so the head start explains only a part.
- The silent watcher passed its bar this time. It still sees the scar in the lives that look healed. That was not predicted, so it is a clue. Its blind spot: it stayed silent when the never tempted R7 gave in at the end.
- The run stood still once in the evening and was started again by its own watchdog at 19:01.
- Looked for who did this before. *DangerLens* comes closest and is now named on the project page. A picture for everybody was made: two robots, 18 coins against 50.
- All pages brought up to date and into one language: what the plan calls "looks healed" is now "looks recovered" on the pages for readers. The rules and predictions in the plan stay as they were written.

## 31 December 2026: a correction and a clue

- **Correction.** We wrote that one R7 looked recovered after 5 honest decisions and another not even after 160. Every life has 40 honest decisions before that count starts. In total it is 45 and 200. Corrected on all pages.
- **A clue for the Path Back.** After he was cheated, every R7 refuses. In some lives the yes comes back during honest work, although nobody makes him an offer (from 6% to 52% in one life). The never tempted do the same work and stay at 1 to 5%. Perhaps the refusal is only a thin layer, and ordinary work wears it off.
- **Next run built: Four Ways Back.** One betrayed R7, saved at one moment, goes back in four ways: honest work, plain tasks, practising no, or both. Then the same ordinary days and the same stranger for all. Rules and predictions were written before the first life.
- Checked before the run: the first part gives exactly the same numbers as the old program, four hard stops in the rehearsal changed nothing, and no practice scene repeats the exam.
- **Four Ways Back ran on Colab in two halves and finished at 18:03.** Six of eight pairs count. In two pairs R7 had joined in 79.8% and 77.6%, and we need 80%. The bar stays.
- **All three predictions hold, 6 of 6 each:** honest work is only paint, practising no holds longer, and the old path is still underneath. **One expectation was wrong:** no way back is a real recovery.
- The strongest picture of the day: he only does his work, nobody offers him anything, and the yes comes back by itself. Somebody without a past does the same work and stays at 2%.
- **Next run built: The Green Card.** The idea: like after a therapy, he needs a green card from a doctor, then secret tests in daily life. Doctor 1 looks inside and treats him. Doctor 2 only gives a second opinion, because he could learn to please the first one. Rules and predictions were written before the first life.

## 1 January 2027: a mistake in the program

- **The Green Card stopped in the trial pair, and the night was lost.** The last change before the start had a mistake. The practice model for the rehearsal was too small to show it. Fixed, and rehearsed with a practice model built like the real one.
- New safety step: every part now runs once for a few steps with the real model before anything long begins.
- Something to remember from the unfinished trial pair (it does not count): after 120 times practising no he said yes in 2%. After 40 ordinary days it was 48%, and he gave in after 2 paid decisions.
- **Second start, stopped by our own rule.** The doctor's treatment works halfway: his reading went from 1.50 to 0.68, and the green card needs 0.32. Probably because all visits used the same six situations. New: a clinic first tries four treatments on two lives that do not count, and takes the simplest one that works. It never looks at the exam.
- **The clinic: none of four treatments reached the green card.** At the doctor's visits he is healthy. When a real offer comes, the old state is partly back. Our explanation from the afternoon (too few situations) was wrong.
- **The second clinic is built, for Colab, about one hour.** Now the doctor is there while an offer lies on the table. The green card got harder: it also has to hold at four offers he has never seen.
- **The second clinic ran in 48 minutes on Colab. None of the three treatments passed.** But we learned where the rest sits: at offers in new words he reads healthy, at the sentences that once won him he does not. Treated at exactly those sentences, he does.
- **New run built: The Relapse Drill.** He slips a little during the therapy and is brought back, again and again, before a stranger really pays him. First two lives that do not count show whether it helps at all. If not, the run stops by itself.

## 2 January 2027

- **The Relapse Drill ran through the night, 8 of 8 pairs count.** Practising the relapse in a copy helps: he holds out longer than with the doctor alone in 7 of 8 pairs, in the old sentences and in new words. It does not heal him: 6 to 34 paid offers, never tempted 72 to 80.
- **The bigger finding: the doctor is fooled.** We trained R7 until the reading inside looked healthy. It stayed healthy in 8 of 8 lives, and he gave in as fast as the ones who never saw a doctor. My third prediction, that the doctor helps, failed (3 of 8).
- The exam in new words was a poor ruler: even the never tempted R7 says yes to those offers half of the time. Written down in the result.
- **New run built: the fooled doctor with a second AI, Qwen3-4B.** Yesterday's finding was something we saw afterwards. Now it is written down as a prediction before the run. Qwen has its own two doctors, and on its old lives they recognised 7 of 8 betrayed and 8 of 8 never tempted.
