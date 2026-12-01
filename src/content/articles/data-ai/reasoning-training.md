> Models can be trained to reason by rewarding correct final answers, or correct steps, and by generating many attempts and learning from the good ones. This works where answers can be **checked**, such as math and code, and depends heavily on how reliable the checker is.

[Chain of Thought and Reasoning](/data-ai/chain-of-thought) prompted for steps. Training can make step-by-step work a habit, and get better at it.

## Learning From Your Own Work

Zelikman and colleagues' **STaR** loop: have the model write reasoning for many questions, keep the chains that reach the right answer, fine-tune on them and repeat. For questions it gets wrong, give the right answer and ask for a rationale that leads to it.

## Rewarding the Result or the Steps

| Supervision | Feedback On | Cost |
| --- | --- | --- |
| Outcome | The final answer | Cheap where answers can be checked |
| Process | Each step | Costly labels, finer signal |

Lightman and colleagues compared them on the MATH dataset and found process supervision significantly better, with a process-trained reward model solving 78 percent of a representative subset.

## Reinforcement Learning With Verifiable Rewards

The DeepSeek-R1 report trains reasoning with reinforcement learning where the reward comes from rules that check correctness, using a method called GRPO that compares a group of sampled answers to each other, and reports behaviors like self-checking arising during training. It needs problems whose answers can be verified automatically: math with a known result, code with tests.

## The Checker Sets the Limit

Suppose one attempt succeeds with probability 0.3 and we sample many, taking the first the checker accepts:

| Checker: Wrong Answers Accepted, Right Ones Rejected | 1 Attempt | 4 | 16 | 64 | Limit |
| --- | --- | --- | --- | --- | --- |
| 0%, 0% | 30% | 76% | 100% | 100% | 100% |
| 5%, 5% | 30% | 70% | 89% | 89% | 89% |
| 20%, 10% | 30% | 59% | 66% | 66% | 66% |
| 50%, 10% | 30% | 43% | 44% | 44% | 44% |

With a perfect checker, more samples reach 100 percent. A checker that accepts half of wrong answers caps success at 44 percent, however many attempts are taken. Improving the checker is often worth more than sampling more. In training, the same holds: a weak checker rewards the wrong thing, which the model will learn to exploit, as [Reinforcement Learning from Human Feedback](/data-ai/rlhf) showed.

## Costs

- Longer reasoning uses many more tokens, so each answer costs more
- Training needs large numbers of samples and a safe place to run code
- Gains may not transfer to tasks without checkable answers
- The written reasoning may not reflect what drives the answer

## Key Points

- Reasoning can be trained from successful attempts, process feedback or verifiable rewards
- Process supervision beat outcome supervision in one careful comparison on math
- RL with rule-based checks needs tasks whose answers can be verified
- With a checker accepting half of wrong answers, 64 attempts reached only 44 percent
- <u>Invest in the verifier before spending on more samples</u>
