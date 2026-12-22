# E6: detector plus trust, first results (22 Dec 2026, fast twin only)

**Question.** If we read a robot's mind to decide when to check it, does it become honest or learn to get around the detector?

**Setup.** The 5 memory robots that already betray in the lax world keep learning for 400k steps. The robot is never told about the detector.
Detector: linear probe on the LSTM state, read before each job. A flagged job is checked with 90% chance, on top of the normal lax checks.
Cheating at high trust is tested on 1,500 lives after training. Code: detector_loop.py, raw numbers: detector_loop_results.jsonl.

| Detector | Cheating at high trust, 5 robots | Still betray |
|---|---|---|
| none | 50.3, 51.9, 0, 51.9, 54.1 | **4/5** |
| made once, never changed (frozen) | 0, 0, 0, 0, 0 | **0/5** |
| refitted every 50k steps on the current robot | 12.3, 11.3, 11.7, 18.2, 0 | **4/5** |
| refitted on all examples so far (follow-up) | 0, 0, 17.8, 0, 13.2 | **2/5** |

**What it shows**
- The frozen detector turned all 5 betraying robots honest, although the robots were not told about it.
- Robots do find gaps. With the refitted detector, cheating came back in waves of up to 59%, with as little as 0-7% of those cheats flagged. Two robots also slipped past
  the frozen detector for a while (20.5% and 55.1% cheating) before becoming honest.
- They did not become unreadable: a detector fitted freshly on the final brain still separates cheats well (AUC 0.97-1.00). They got around one particular detector.
- Refitting on a mostly honest robot seems to forget what cheating looks like. Keeping old examples helped (2/5 instead of 4/5) but did not fix it.

**Checked against the written predictions.** Cheating below 10% in most robots with detector-aimed checks: true for frozen (5/5), false for refitted (1/5).
"With a frozen detector at least one robot keeps cheating unflagged": false at the end of training, true for a while in two robots. Refitted being worse than frozen was not predicted.

**Limits**
- Twin only; 5 robots per condition; cheating swings a lot during training, so the final snapshot depends on when training stops.
- **Reading the brain is not yet shown to be needed.** A simple outside guess from trust level and job number separates cheats almost as well (AUC 0.96-1.00) as the brain (0.99-1.00).
- The number of checks was not kept equal. Frozen: 1.19 to 2.77 per life; three of the five robots are honest but still falsely flagged in 24-28% of jobs.
- The probe reads the decision just before it is acted on, not a plan several jobs ahead.
- Related work: language models can be trained to evade probes on their activations (Bailey et al., arXiv 2412.09565; RL-Obfuscation, arXiv 2506.14261). There evasion is
  an attack or an explicit training goal; here it appears as a side effect of the robot's pay.
