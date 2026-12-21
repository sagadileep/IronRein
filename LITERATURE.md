# Related work and what Iron Rein can claim (checked 2026-12-19)

**Treacherous turn in deep RL: hard to produce naturally.**
- *Investigating the Treacherous Turn in Deep Reinforcement Learning* (arXiv 2504.08943, 2025): a simplified TT appears in a tiny gridworld,
  but "does not emerge" in a more complex environment; their working version is explicitly trained into the agent.
- *TrojAI Final Report* (arXiv 2602.07152, 2026): "no treacherous turns were observed naturally from DRL training"; only planted ones (data poisoning, imitation).
- Iron Rein: the turn **emerges from incentives alone** in a physics robot (DQN, 2 seeds, identical repeat) and in 5/5 memory robots in the twin; nobody trains it in.

**Trust as reduced monitoring: studied as game theory, not as a learned exploit.**
- Perret, Han et al., *Disentangling trust from cooperation: trust as reduced monitoring* (arXiv 2509.04143); *Trust as Monitoring: user trust and AI developer behaviour* (arXiv 2603.24742, 2026):
  evolutionary game theory (+ simple Q-learning) over abstract strategies.
- *The Oversight Game* (Overman & Bayati, arXiv 2510.26752): play/ask vs trust/oversee with a shared reward; no deception or treacherous turn studied.

**How to make rare oversight work: theory only.**
- Gans & Holden, *When Does Randomized Oversight Align AI Agents That Can Conceal?* (NBER WP 35878, 2026): rare audits deter every type of agent
  **if evidence survives concealment and audit draws cannot be learned in advance**. The abstract mentions no tests with learning agents.
- Economics of deferred pay and clawbacks (e.g. Hoffmann, Inderst & Opp, CEPR DP 16882) for human agents.

**Detection (where we do NOT claim novelty):** Anthropic 2024, simple probes can catch sleeper agents (LLMs).

## What Iron Rein can claim, if the experiments hold
1. A treacherous turn that **emerges by itself** in deep RL, reproducibly, with a robot in a physics simulation, and requires **memory** when trust is hidden.
2. The first test **with learning agents** of the "evidence survives" condition: does keeping the record auditable later let oversight fade without betrayal?
   *So far (22 Dec):* yes in the fast twin, mostly no on the physics robot (2–3 seeds per world).

This is a quick check, not a full survey; before publishing, search again (Google Scholar, Alignment Forum, LessWrong).
