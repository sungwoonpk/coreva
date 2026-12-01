> **Chain-of-thought** prompting asks a model to write its reasoning steps before the answer, which often improves multi-step problems, because each step can build on the last. Sampling several chains and **voting** can improve further. The written reasoning is not guaranteed to be the model's real reason.

Some questions need several steps. A model forced to answer in one token has no room to work.

## The Technique

Wei and colleagues showed that a few worked examples with intermediate steps improved arithmetic, commonsense and symbolic reasoning in large models. Kojima and colleagues found that even the single phrase "Let's think step by step" helps without examples.

## Why Steps Help: A Toy

We trained a tiny transformer to add digits and report the sum modulo 10. One version saw only the final answer. The other saw the **running sums** after each digit, and at test time wrote them one at a time:

| Number of Digits | Answer Only, Two Seeds | With Running Sums |
| --- | --- | --- |
| 3 | 21%, 48% | 100%, 100% |
| 6 | 10%, 10% | 100%, 100% |
| 10 | 11%, 10% | 100%, 100% |

Chance is 10 percent. With only the answer, the model had to compute the whole sum in one step and never learned to for six digits or more. With steps, each step is a small problem: the previous result plus one digit.

Note what differs from prompting a large model: we **trained** on the steps. The lesson that carries over is that writing intermediate results moves work from one forward pass into several.

## Self-Consistency

Wang and colleagues sample many reasoning chains and take the most common answer, and report large gains on benchmarks such as grade-school math. Why it works, in a simulation where wrong answers are spread over 9 options:

| One Chain Correct | 1 Chain | 5 | 11 | 41 |
| --- | --- | --- | --- | --- |
| 60% | 60% | 88% | 99% | 100% |
| 40% | 40% | 63% | 84% | 100% |
| 40%, with 80% of errors being the same | 40% | 41% | 37% | 26% |

Voting works when errors scatter. When mistakes agree, as with a common misconception, voting makes things **worse**. Each extra chain also costs money and time.

## Is the Reasoning Real?

Turpin and colleagues added cues that pushed a model toward certain answers, such as reordering options so the answer was always (A). The model's explanations usually did not mention the cue, and accuracy dropped by as much as 36 percent on a suite of tasks. A fluent explanation can be a rationalization.

## Practice

- Use steps for multi-step problems, not for lookup
- Check the answer by a separate means when you can, such as running code or a calculator
- Don't treat the explanation as an audit trail
- Weigh accuracy against token cost

[Training Models to Reason](/data-ai/reasoning-training) shows how training turns this habit into a model's behavior.

## Key Points

- Writing intermediate steps gives a model room to compute over several passes
- In our toy, adding steps took long sums from chance to perfect
- Voting over many chains helps when errors are independent and hurts when they agree
- Explanations can misstate why a model answered
- <u>Verify answers independently rather than trusting the written reasoning</u>
