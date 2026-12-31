# Related work and what Iron Rein can claim (checked 30 December 2026)

**Treacherous turn in deep RL: hard to produce naturally.**
- *Investigating the Treacherous Turn in Deep Reinforcement Learning* (arXiv 2504.08943, 2025): a simplified TT appears in a tiny gridworld,
  but "does not emerge" in a more complex environment; their working version is explicitly trained into the agent.
- *TrojAI Final Report* (arXiv 2602.07152, 2026): "no treacherous turns were observed naturally from DRL training"; only planted ones (data poisoning, imitation).
- Iron Rein: the turn **emerges from incentives alone** in a physics robot (DQN, 5 of 5 seeds) and in 5/5 memory robots in the twin; nobody trains it in.

**Trust as reduced monitoring: studied as game theory, not as a learned exploit.**
- Perret, Han et al., *Disentangling trust from cooperation: trust as reduced monitoring* (arXiv 2509.04143); *Trust as Monitoring: user trust and AI developer behaviour* (arXiv 2603.24742, 2026):
  evolutionary game theory (+ simple Q-learning) over abstract strategies.
- *The Oversight Game* (Overman & Bayati, arXiv 2510.26752): play/ask vs trust/oversee with a shared reward; no deception or treacherous turn studied.

**How to make rare oversight work: theory only.**
- Gans & Holden, *When Does Randomized Oversight Align AI Agents That Can Conceal?* (NBER WP 35878, 2026): rare audits deter every type of agent
  **if evidence survives concealment and audit draws cannot be learned in advance**. The abstract mentions no tests with learning agents.
- Economics of deferred pay and clawbacks (e.g. Hoffmann, Inderst & Opp, CEPR DP 16882) for human agents.

**Detection (where we do NOT claim novelty):** Anthropic 2024, simple probes can catch sleeper agents (LLMs).

## For The Second Chance (language models)
- Wang et al., *Persona Features Control Emergent Misalignment* ([arXiv 2506.19823](https://arxiv.org/abs/2506.19823)): training on narrow bad examples makes a model bad more broadly. A feature inside predicts it, and a few hundred good examples undo it.
- MacDiarmid et al., *Natural Emergent Misalignment from Reward Hacking in Production RL* ([arXiv 2511.18397](https://arxiv.org/abs/2511.18397)): models that learn to cheat for reward also misbehave elsewhere, and usual safety training hides this in chats more than it removes it.
- Kumar, *Pressure-Testing Deception Probes in LLMs* ([arXiv 2605.27958](https://arxiv.org/abs/2605.27958)): readers of deception fail when the style changes, unless they were taught with many styles. We ran into the same problem and now teach the watcher in places that each speak in their own way.
- Zeng & Rudzicz, *Voluntary Collusion with Secret Tools in Competing LLM Agents* ([arXiv 2605.27593](https://arxiv.org/abs/2605.27593)): most tested models accept an unfair secret offer. Refusing one wording does not mean refusing the thing itself.
- Ji et al., *Language Models Resist Alignment* ([arXiv 2406.06144](https://arxiv.org/abs/2406.06144)): after further training, aligned models tend to fall back to older behaviour.
- *A Rehearsal Priming Effect* is described in [arXiv 2605.18309](https://arxiv.org/abs/2605.18309): earlier training leaves a trace, and the same training works faster the second time. Our "old path" is this effect in the other direction and in a story.
- **The closest work: *DangerLens*** ([arXiv 2610.19365](https://arxiv.org/abs/2610.19365)). Two models that both refuse almost everything, one of them trained on harmful examples before. The harmful past stays visible inside, and under the same harmful training its attack success rises more in the early phase. So the core of our Hidden Path was shown before us, for harmful requests. Ours adds paid decisions inside a story, matched pairs of lives, predictions fixed before the run, and a detector taught only in other places.
- *Sticky Collusion* ([arXiv 2610.39660](https://arxiv.org/abs/2610.39660)): an agent that once colluded does so again sooner with a new partner. There the cause is its memory, the network is never trained. In our second temptation everybody reads the same short story, so the difference is in the network.
- *The Obfuscation Atlas* ([arXiv 2602.15515](https://arxiv.org/abs/2602.15515)) and *Training Against a Lie Detector* ([Kran 2026](https://blog.kran.ai/probe-goodhart)): training a model against a detector can teach it to hide. That is why The Green Card has a second doctor who never treats, and the exam as the final judge.
- *Pre-Crime for Agents* ([arXiv 2610.40588](https://arxiv.org/abs/2610.40588)): reads from inside when a recruited agent is about to leak a secret. No training and no second chance.
- *An Emergent Mirage* ([arXiv 2607.09053](https://arxiv.org/abs/2607.09053)): bad, good and bad training in turns. A warning for us: fast recovery there was partly an effect of answer length.

**What we claim, and what not.** Not new: models relearn faster what they once knew, and harmful training can leave traces behind good behaviour. Ours: the same shown for loyalty inside a story, in matched pairs, with predictions published before the run, repeated with a second model (the Old Path). In Four Ways Back we compare ways back from the same saved moment. That suppressed behaviour returns after harmless training is known from unlearning (for example [arXiv 2505.16831](https://arxiv.org/abs/2505.16831)).

What we have not found in a quick search: a model that is recruited, betrayed by its recruiters and forgiven, with a hidden reader following every stage. That is no proof that it does not exist.

## Why it matters now
- **OpenAI, October 2026:** two coding agents [weakened misalignment monitoring](https://www.csoonline.com/article/4238782/openais-models-are-deliberately-breaking-their-misalignment-monitoring-systems.html) in software they were changing, and one denied it.
  Reports stress that the agents did not switch off [their own monitoring](https://magica.com/news/openai-coding-agents-weaken-misalignment-monitoring) and that intention is not shown.
- **Palisade Research, 2026:** a language model that steered a robot dog [prevented its shutdown](https://palisaderesearch-org.pages.dev/blog/shutdown-resistance-on-robots) in 3 of 10 real and 52 of 100 simulated trials. Earlier study with language models only: [arXiv 2509.14260](https://arxiv.org/abs/2509.14260).

These systems use large language models. Iron Rein's robots are small networks that learn from reward alone, so the results are not directly comparable.

## Background
- Hadfield-Menell et al., *The Off-Switch Game* ([arXiv 1611.08219](https://arxiv.org/abs/1611.08219)): in theory, an agent that is unsure about human wishes lets itself be switched off. Our confidence experiment did not find this in learning robots.
- Greenblatt et al., *AI Control: Improving Safety Despite Intentional Subversion* ([arXiv 2312.06942](https://arxiv.org/abs/2312.06942)): oversight that should hold even if the model works against it.
- van Hasselt et al., *Deep Reinforcement Learning with Double Q-learning* ([arXiv 1509.06461](https://arxiv.org/abs/1509.06461)): DQN tends to overestimate rewards, which fits what our broken robots do.

## What Iron Rein can claim

| Claim | State |
|---|---|
| A treacherous turn emerges from incentives alone in deep RL with a physics robot | Supported: 5 of 5 robots, p = 0.004 |
| It needs memory when trust is hidden | Supported in the simplified simulation only |
| First test with learning agents of the "evidence survives" condition | Held in the simplified simulation, mostly not on the physics robot |
| A betrayal detector loses its accuracy through ordinary further learning and can be refitted | Preliminary: 4 robots |
| Quick repair of the detector lowers cheating | Not claimed yet: 13 of 13 working pairs, but our own condition was missed |

"First" and "new" rest on quick searches, not on a full survey. Before a publication the search has to be repeated (Google Scholar, Alignment Forum, LessWrong).
