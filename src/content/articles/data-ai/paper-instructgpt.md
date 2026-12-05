> The 2022 InstructGPT paper, by Long Ouyang and colleagues at OpenAI, showed that fine-tuning GPT-3 with **human feedback** made it follow instructions far better. People preferred answers from a 1.3 billion parameter tuned model over those from the 175 billion original.

The app's assistant is asked to "write a short, polite reply declining this offer". A model trained to continue text might continue it with three more offers. [How Chain-of-Thought Prompting Elicits Reasoning](/data-ai/paper-cot) steered behavior from the prompt. The wish here is a model that takes an instruction as an instruction by default.

## Three Steps

<figure class="diagram">
<div class="flow">
<div class="node">1. Fine-tune on<br>written answers</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">2. Learn reward<br>from rankings</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">3. Optimize<br>that reward</div>
</div>
<figcaption>Rankings are easier for people to give than perfect answers, and the reward model spreads them to new outputs</figcaption>
</figure>

A team of 40 contractors did the labeling. The data was small next to pretraining:

| Dataset | Prompts |
| --- | --- |
| Demonstrations | About 13,000 |
| Rankings, for the reward model | 33,000 |
| Reinforcement learning, no labels | 31,000 |

Step 3 used an algorithm called PPO, with a penalty for drifting far from the step 1 model.

## The Evidence

| Measure | Result |
| --- | --- |
| 175B tuned model preferred over GPT-3 | 85% of the time |
| Over GPT-3 given a helpful prompt | 71% of the time |
| Making things up when told to stick to the input | 21%, against 41% for GPT-3 |
| Truthful and informative answers on a truthfulness test | About twice as often |
| Toxic output when asked to be respectful | About 25% less |
| Bias benchmarks | No significant improvement |

## What the Authors Warned

Tuning cost some performance on standard language benchmarks, which they called an **alignment tax**, and reduced by mixing ordinary text training back in. The model still made simple mistakes: ignoring instructions, inventing facts, hedging and accepting false premises.

They were also careful about whose preferences these were: the labelers' and researchers', on mostly English prompts, not human values in general.

## Where It Fits

The method had roots. In 2020 the same lab used human rankings and reinforcement learning to improve summaries. The recipe has a weak spot too: the reward model is only a stand-in, and pushing hard against it eventually makes true quality worse, which Leo Gao, John Schulman and Jacob Hilton measured in 2022.

[Reinforcement Learning from Human Feedback](/data-ai/rlhf) runs these effects on a small problem, and [Supervised Fine-Tuning and Instruction Tuning](/data-ai/sft) covers step 1.

Tuning decides how a model behaves. How large to build it, and how much text to give it, is the question of [How Chinchilla Balances Model Size and Data](/data-ai/paper-chinchilla).

## Key Points

- Demonstrations, then rankings, then reinforcement learning against a learned reward
- A far smaller tuned model was preferred to the much larger untuned one
- <u>Following what people meant was a matter of training on their feedback, not only of size</u>
- It still made errors, and it reflected the preferences of a particular group
