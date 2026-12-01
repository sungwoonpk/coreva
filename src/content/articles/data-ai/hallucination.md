> A language model can state false things fluently, called **hallucination**. It arises partly because models predict likely text, partly because facts seen once or never cannot be learned reliably, and partly because tests reward guessing over saying "I don't know". Reducing it takes retrieval, checking and honest scoring.

A wrong answer from a model looks exactly like a right one: same confidence, same grammar.

## Why It Happens

- The objective is to predict plausible next tokens, not to check truth
- Rare facts have little evidence
- Training and evaluation often reward an answer over an admission of ignorance

Kalai and colleagues argue that hallucinations come from the statistics of the training and grading setup. Among their results: for facts with no pattern to infer, such as birthdays, a base model's error rate should be at least about the share of training facts that appear **only once**. If 20 percent of birthdays appear once, expect at least that much error on them.

## Facts Seen Once

In a simulation, 20,000 facts had very uneven popularity, as real ones do:

| Fact Mentions in Training | Facts Seen at All | Mentions That Are Single | Accuracy on Questions Asked by Popularity | Accuracy on Questions Asked Evenly |
| --- | --- | --- | --- | --- |
| 5,000 | 10% | 30.8% | 65% | 6% |
| 50,000 | 47% | 10.2% | 86% | 34% |
| 500,000 | 98% | 0.3% | 99% | 95% |

Our learner remembers a fact reliably if it saw it twice, half the time after once and almost never otherwise. Popular questions look fine long before rare ones do. A model that answers everything is wrong most often on the long tail, which is where users rarely check.

## Scoring Rewards Guessing

If a wrong answer costs nothing, guessing always helps. With a penalty, there is a threshold:

| Cost of a Wrong Answer, With a Right One Worth 1 | Answer Only If Confidence Exceeds |
| --- | --- |
| 0 | 0% |
| 1 | 50% |
| 3 | 75% |
| 9 | 90% |

Scoring that treats "I don't know" as simply wrong teaches a system to guess. The authors above argue for changing how common evaluations grade.

## Ways to Reduce It

| Approach | Helps With |
| --- | --- |
| Retrieval of sources | Facts the model lacks, see [Retrieval-Augmented Generation (RAG)](/system-design/rag) |
| Asking for citations and checking them | Unsupported claims |
| Verification by code or tools | Math, lookups |
| Training and scoring that reward abstaining | Overconfident guessing |
| Consistency across samples | Flags uncertain answers |

None removes it. Retrieval can pull wrong or missing documents, and a model can misread a good one.

## Other Limits

- **Knowledge cutoff**: nothing after training
- **Long inputs**: information in the middle is used less, as in [In-Context Learning and Prompting](/data-ai/in-context-learning)
- **Arithmetic and counting** without tools
- **Reasoning** that sounds right and is wrong, as [Chain of Thought and Reasoning](/data-ai/chain-of-thought) showed

## Key Points

- Models produce plausible false statements, and confidence in the wording is no guide
- Facts seen once or never in training bound what can be recalled reliably
- Grading that ignores abstention rewards guessing
- Retrieval, verification and abstention reduce but don't remove errors
- <u>Verify claims that matter, and let the system say it doesn't know</u>
