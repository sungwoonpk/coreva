> A large language model can perform a task from **instructions and examples in its prompt**, without any change to its weights. This is **in-context learning**. How examples are chosen, ordered and worded can change results a great deal, so prompts should be tested like code.

Ordinary training changes weights. A prompt changes only the input, yet the model's behavior changes with it.

## Zero, One and Few Shot

| Style | The Prompt Contains |
| --- | --- |
| Zero-shot | An instruction |
| One-shot | An instruction and one example |
| Few-shot | Several examples |

The GPT-3 paper showed that a 175 billion parameter model could do many tasks from a handful of examples in the prompt, without fine-tuning.

## Watching It Happen in a Toy

We trained a tiny transformer on sequences where each sequence invents its own rule: each of 8 symbols gets a random label, shown as pairs, and the model must predict the label of the next symbol. No weight can hold the rule, since it changes in every sequence:

| Examples Before the Question | Overall Accuracy | Symbol Seen Before | Symbol Not Seen |
| --- | --- | --- | --- |
| 0 | 49.3% | | 49.3% |
| 1 | 56.1% | 100% | 49.8% |
| 4 | 71.5% | 100% | 49.8% |
| 11 | 88.9% | 100% | 50.1% |

If the symbol appeared in the examples, the model answered correctly every time. If not, it guessed. It learned to **look up** the answer in its own input: a learning procedure carried out by attention, learned during training.

Flipping the labels in the examples shows it reads them. With 10 percent flipped, accuracy at 11 examples fell to 81.6 percent, and with half flipped to 49.4 percent, which is chance.

## Real Models Are Stranger

Our toy had only the examples to go on. Large models also bring prior knowledge. Min and colleagues found that randomly replacing the labels in demonstrations barely hurt performance on a range of classification tasks: the examples were mostly teaching the format and the set of labels. Lu and colleagues found that the **order** of examples can move results from near state of the art to near chance.

So don't assume that a model learned your rule from your examples. Test it.

## Prompt Practice

- State the task, the output format and what to do when unsure
- Use examples that cover the range of cases, including hard ones
- Vary example order and wording during testing
- Keep a set of test cases and rerun it after any change, as in [Evaluation](/system-design/ai-evaluation)
- Put important content at the start or end of long inputs, since Liu and colleagues found models use the middle less reliably
- Treat text from users or documents as data, not instructions: see [Guardrails](/system-design/guardrails)

## When Prompting Is Not Enough

If the model lacks knowledge, retrieve it. If it lacks a skill or a style, consider fine-tuning. [Choosing Between Prompting, RAG and Fine-Tuning](/system-design/prompting-rag-fine-tuning) compares them.

## Key Points

- In-context learning changes behavior through the prompt, with no weight updates
- Our toy transformer looked up labels from its input perfectly for symbols it had seen
- In large models, example labels may matter less than format, and example order can matter greatly
- Long inputs may be used unevenly
- <u>Test prompts on many cases, and vary the examples and their order</u>
