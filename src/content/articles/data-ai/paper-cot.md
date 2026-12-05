> **Chain-of-thought prompting**, studied by Jason Wei and colleagues at Google in 2022, shows a model worked examples that write out the steps before the answer. Large models then wrote steps of their own and solved far more arithmetic and reasoning problems. The weights don't change at all.

A student asks the app's assistant: three books at 12,000 each, a 10% bundle discount, then 3,000 for delivery, what do I pay? [How GPT-3 Learns from Examples in the Prompt](/data-ai/paper-gpt3) showed that examples set the task. Here the examples show only question and answer, and the model jumps straight to a number.

## The Change

Write the examples the way a careful student would:

| Prompt Style | What the Example Answer Looks Like |
| --- | --- |
| Standard | The answer is 35,400 |
| Chain of thought | Three books cost 36,000. The discount is 3,600, leaving 32,400. With delivery, 35,400 |

The paper used eight such examples, written by the authors, and asked nothing else of the model.

## The Evidence

On GSM8K, a set of school math word problems, Google's 540 billion parameter PaLM went from 17.9% to 56.9% correct.

<figure class="chart">
<div class="hbars" role="img" aria-label="GSM8K accuracy with and without chain of thought">
<div class="hbar"><span>Standard prompting</span><span class="track"><span class="fill" style="--w: 31%"></span></span><span class="value">17.9%</span></div>
<div class="hbar peak"><span>Chain of thought</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">56.9%</span></div>
</div>
<figcaption>Same model and weights. Only the worked examples in the prompt differ</figcaption>
</figure>

Size mattered. Small models produced fluent but illogical chains, and some did worse than with standard prompting. The gain appeared at around 100 billion parameters in these experiments. It was also small on problems that need only one step.

## Is It the Words or the Extra Room?

The authors tested two other explanations. Prompting for a row of dots of the same length, extra room with no content, did about as well as standard prompting. Asking for only the equation helped little on GSM8K, whose questions are too involved to turn straight into one. The reasoning written in words was doing work.

The same year Takeshi Kojima and colleagues found that no examples were needed: adding "Let's think step by step" took one large model from 10.4% to 40.7% on GSM8K.

## What the Chain is Not

It's tempting to read the steps as the model's real reasoning. In 2023 Miles Turpin and colleagues slipped hidden biases into prompts, such as making the correct choice always "(A)" in the examples. Models followed the bias, wrote plausible reasoning for the wrong answer and rarely mentioned it. Accuracy dropped by as much as 36%.

So check the answer, and treat the explanation as text that may or may not reflect the cause.

## What Followed

[Chain of Thought and Reasoning](/data-ai/chain-of-thought) adds sampling many chains and voting, and [Training Models to Reason](/data-ai/reasoning-training) moves the habit from the prompt into the weights. Making a model follow what people want, not only continue text, needed training of another kind: [How InstructGPT Learns from Human Feedback](/data-ai/paper-instructgpt).

## Key Points

- Worked examples with written steps lead large models to reason step by step
- The gain was large on multistep problems and showed up in large models, not small ones
- <u>Prompting alone raised one model's math score from about 18% to 57%</u>
- A written chain can be plausible and still not be why the model answered as it did
