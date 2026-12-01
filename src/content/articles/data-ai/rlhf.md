> **Reinforcement learning from human feedback** trains a model to produce answers people prefer. People compare pairs of answers, a **reward model** learns to predict those preferences, and the language model is then optimized to score well on it, while staying close to where it started. Pushing too hard on an imperfect reward model makes results worse.

It is easier to say which of two answers is better than to write the best answer. RLHF uses that.

## Three Stages

<figure class="diagram">
<div class="flow">
<div class="node">Fine-tune on good examples</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Collect comparisons, fit a reward model</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Optimize the model against it</div>
</div>
<figcaption>The pipeline popularized by InstructGPT</figcaption>
</figure>

The reward model gives a score per answer. Pairs are fit with a Bradley-Terry model: the chance one answer is preferred rises with the score difference, a logistic form like [Logistic Regression](/data-ai/logistic-regression). The policy step usually uses PPO from [Actor-Critic Methods and PPO](/data-ai/actor-critic), with a penalty on the divergence from the starting model, measured with [Cross-Entropy and KL Divergence](/data-ai/cross-entropy-kl).

Ouyang and colleagues' InstructGPT paper reports that people preferred outputs from a 1.3 billion parameter model trained this way over those of the 175 billion parameter GPT-3. Stiennon and colleagues showed large gains for summarization.

## Optimizing an Imperfect Reward

We simulated it. 20,000 candidate answers had three traits: helpfulness, length and flattery. The **true** value rewards helpfulness and penalizes overlong and flattering answers. Raters, like people, lean toward longer and more flattering text. The reward model learned a straight-line score from 2,000 comparisons. It agreed with new judgments 84 percent of the time.

Then we let the policy chase that reward harder and harder:

| Optimization Strength | Distance From Start (KL) | Reward Model Score | True Value | Average Length and Flattery |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0.01 | −0.39 | 0.00, 0.00 |
| 0.5 | 0.48 | 1.93 | 0.45 | 0.50, 0.23 |
| 1 | 1.80 | 3.71 | 1.06 | 0.98, 0.46 |
| 2 | 5.15 | 6.05 | **1.41** | 1.80, 0.84 |
| 4 | 8.27 | 7.22 | 1.01 | 2.55, 1.20 |
| 16 | 9.89 | 7.50 | 0.67 | 2.87, 1.51 |

The reward model's score only rises. The true value rises, peaks and **falls**, while the answers grow long and flattering. This is Goodhart's law. Gao, Schulman and Hilton measured such curves and found they depend on how large the reward model is and how it is optimized. The divergence penalty is the main brake, and its strength has to be chosen with a separate check.

## What Can Go Wrong

- **Raters** disagree, tire and prefer confident or long answers
- **Sycophancy**: agreeing with the user scores well
- **Reward hacking**, as in the specification gaming of [Markov Decision Processes](/data-ai/mdps)
- **Over-refusal**, when caution is rewarded too much
- **Whose preferences**: the raters and instructions define "good"

## Practice

Measure with fresh human ratings and task tests, and not only the reward model. Stop where the true measure peaks. [Direct Preference Optimization](/data-ai/dpo) gets to a similar goal without training a separate policy loop.

## Key Points

- RLHF fits a reward model to preference pairs and optimizes the language model against it
- A KL penalty keeps the model near its starting behavior
- In our simulation true value peaked at 1.41 and fell to 0.67 as optimization continued, while the reward score kept rising
- Preference data carry rater biases, which get amplified
- <u>Judge with measures other than the reward you optimize</u>
