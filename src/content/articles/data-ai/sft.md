> A pretrained model continues text. **Supervised fine-tuning** trains it further on examples of the behavior we want, such as instructions with good answers. **Instruction tuning** covers many tasks at once and helps the model handle new ones. It changes what the model does with knowledge it largely already has.

[Autoregressive and Masked Pretraining](/data-ai/pretraining-objectives) ended with a model that imitates documents. Ask it a question and it may reply with another question. We want it to answer.

## The Recipe

Collect pairs of instruction and good response, format each as one text with markers for who is speaking, and train with the same next-token loss, usually only on the response part, at a small learning rate.

## A Toy of the Change

We trained a tiny model on addition modulo 10, "a + b =", where half the training "worksheets" had the answer and half left a blank. Then we fine-tuned on only 30 of the 100 possible sums, always answered, and tested on the other 70:

| Model | Writes an Answer | Correct | Correct if Forced to Pick a Digit |
| --- | --- | --- | --- |
| Pretrained only | 46% | 36% | 100% |
| Plus 20 fine-tuning steps | 89% | 97% | 99% |
| Plus 60 steps | 97% | 97% | 97% |
| Plus 200 steps | 98% | 87% | 87% |
| No pretraining, same 200 steps | 100% | 0% | 0% |

Three lessons. The pretrained model **knew** every sum but usually did not say so. Brief tuning made it answer, including sums it was never tuned on. Longer tuning on a narrow set **damaged** knowledge: correctness fell to 87 percent. And a model trained from scratch learned to answer confidently and always wrong on new sums.

## Instruction Tuning

Wei and colleagues' FLAN fine-tuned a 137 billion parameter model on over 60 tasks phrased as instructions and found it outperformed the original on unseen task types, beating the zero-shot 175 billion parameter GPT-3 on 20 of 25 datasets. Variety of tasks, scale and natural phrasing all mattered.

## Data Is the Product

- **Quality** beats quantity: models copy errors, verbosity and tone
- **Coverage**: include refusals and "I don't know" where right, or the model learns to always answer
- **Consistency**: conflicting styles average badly
- **Licensing** and privacy apply to the examples

## Limits

Fine-tuning shapes behavior more than it adds facts. Teaching new facts this way can increase confident errors, related to [Hallucination and the Limits of Language Models](/data-ai/hallucination). For facts that change, retrieval is better, as in [Retrieval-Augmented Generation (RAG)](/system-design/rag). Preference-based methods come next, in [Reinforcement Learning from Human Feedback](/data-ai/rlhf).

## Key Points

- Supervised fine-tuning trains on examples of desired responses
- Our pretrained toy knew the sums but rarely answered, and 20 steps fixed it
- Too much narrow tuning reduced accuracy on unseen sums from 97 to 87 percent
- Instruction tuning across many tasks improves performance on new ones
- <u>Evaluate on cases outside the tuning data, and stop before the model forgets</u>
