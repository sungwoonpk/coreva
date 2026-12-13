> **Direct preference optimization** trains a model straight from preference pairs with a simple classification-style loss, with no separate reward model or reinforcement learning loop. It works by noticing that for the KL-penalized objective, the best policy can be written in terms of the reward, so the reward can be read from the policy itself.

[Reinforcement Learning from Human Feedback](/data-ai/rlhf) needs a reward model, then a second, fragile optimization. DPO does both in one step.

## The Trick

With a penalty β on divergence from a reference model, the optimal policy is the reference model reweighted: π(y) ∝ π_ref(y) · exp(r(y) / β). Turned around, the reward is β times the log of the ratio π / π_ref, up to a constant. Substitute that into the preference model, and the loss for a pair where w is preferred over l is:

−log σ( β · [ log π(w)/π_ref(w) − log π(l)/π_ref(l) ] )

where σ is the sigmoid. It is ordinary supervised training on pairs.

DPO was introduced in 2023 as a simpler alternative to RLHF, which is complex and often unstable.

## Does It Match?

In the setup of the previous article, where answers are scored by a linear model over three traits, we fit DPO on the same 2,000 pairs and compared with a reward model followed by the closed-form policy:

| β | DPO Policy: True Value | Reward Model Policy: True Value | Largest Difference in Any Probability |
| --- | --- | --- | --- |
| 1 | 1.058 | 1.058 | under 10⁻⁹ |
| 4 | 0.054 | 0.054 | under 10⁻¹² |
| 0.25 | 1.033 | 1.006 | 0.029 |

With β = 1 and 4 the two are identical, and the learned weights are the reward model's: 1.66, 0.97 and 0.46. At β = 0.25 our optimizer had not fully converged, which accounts for the gap. This agreement holds in a simple setting with matching model forms. With neural language models, the two methods can behave differently in practice.

## In Practice

| | RLHF With PPO | DPO |
| --- | --- | --- |
| Models in training | Policy, reference, reward, value | Policy and reference |
| Needs sampling during training | Yes | No |
| Tuning | Many settings | Mostly β and learning rate |
| Uses data | Can generate new outputs to score | Only the pairs collected |

Because DPO only sees collected pairs, it can't explore new answers, and it can move probability to answers neither preferred. Variants add generation, regularization and different losses.

## Cautions

- The same rater biases flow through, since DPO optimizes the same objective
- Watch length and style drift
- Evaluate on fresh judgments
- Keep the reference model fixed during training

## Key Points

- DPO trains directly on preference pairs with a sigmoid loss
- It rests on the closed form of the KL-penalized optimum
- On our simple problem it matched a reward-model policy to within 10⁻⁹ at β = 1
- It is simpler than RLHF with PPO and limited to the data collected
- <u>Treat DPO as the same objective as RLHF, with the same biases</u>
