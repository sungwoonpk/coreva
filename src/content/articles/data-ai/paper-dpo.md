> **Direct preference optimization**, from Rafael Rafailov and colleagues at Stanford in 2023, trains a language model on pairs of preferred and rejected answers with one simple classification loss. It showed that the separate reward model and the reinforcement learning of the usual method can be folded into that loss.

The app has thousands of cases where a person preferred one reply over another. [How InstructGPT Learns from Human Feedback](/data-ai/paper-instructgpt) would use them to train a reward model, then run reinforcement learning against it: two more models in memory, sampling during training and delicate settings.

## The Insight

The usual goal asks for high reward while staying close to a starting model. The paper noted that the best policy for that goal has a known form, which can be turned around: the reward is expressed by how much more likely the policy makes an answer than the starting model does. Put that into the loss used to learn preferences, and no reward model is left.

<figure class="diagram">
<div class="flow">
<div class="node">Preferred and<br>rejected answers</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">How much more likely is each<br>than under the start model?</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Push the preferred<br>one ahead</div>
</div>
<figcaption>Only the probabilities of given answers are needed, so nothing is sampled during training</figcaption>
</figure>

## How the Loss Behaves

Let the **margin** be that shift for the preferred answer minus the shift for the rejected one, times a strength setting. The loss is minus the logarithm of the sigmoid of the margin. We computed it:

| Margin | Loss | Push on the Pair |
| --- | --- | --- |
| −2, clearly the wrong way round | 2.13 | 0.88 |
| 0, no preference yet | 0.69 | 0.50 |
| 2 | 0.13 | 0.12 |
| 5, already settled | 0.007 | 0.007 |

Pairs the model has wrong get most of the push, and settled pairs fade out.

## The Evidence

The tests used models of up to 6 billion parameters on three tasks: steering the sentiment of movie review continuations, summarizing forum posts and answering in dialogue. DPO matched or beat the reinforcement learning method on them and beat its best case on summarization. The latter two were judged by GPT-4, checked against a human study.

The authors listed open questions: how it generalizes beyond the data, how over optimization shows up and whether it holds at far larger sizes.

## The Later Argument

In 2024 Shusheng Xu and colleagues argued that DPO has basic limitations, and in their tests a carefully run PPO beat it across dialogue and code tasks. The fair reading is that DPO is much simpler and often good, while the longer method can still win when run well and fed enough effort.

[Direct Preference Optimization](/data-ai/dpo) shows the method on a small problem and where it goes wrong.

All these language papers learn from text or from people. The last paper in this phase learns from consequences instead: [How Deep Q-Networks Learned to Play Atari](/data-ai/paper-dqn).

## Key Points

- DPO learns from preference pairs with a single classification loss
- The policy itself plays the role of the reward model
- <u>It removed the reward model and sampling loop, which made preference tuning far simpler to run</u>
- Tests were on models up to 6 billion parameters, and later work disputes that it matches well run reinforcement learning
