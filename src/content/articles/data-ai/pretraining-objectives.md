> **Pretraining** teaches a model language from huge amounts of unlabeled text by having it predict hidden parts of the text itself. **Autoregressive** training predicts the next token from the earlier ones. **Masked** training hides some tokens and predicts them from both sides. The choice shapes whether the model can generate and how well it understands.

No one can label billions of sentences, and no one needs to: the text supplies the answers. This is [Self-Supervised and Contrastive Learning](/data-ai/self-supervised) at its largest.

## Next Token

For the text "the book is in good condition", autoregressive training creates an example at every position:

| Input | Target |
| --- | --- |
| the | book |
| the book | is |
| the book is | in |
| the book is in | good |
| the book is in good | condition |

One sentence of 6 words gives 5 training targets, all computed in one pass with a causal mask, as in [Self-Attention](/data-ai/self-attention). The loss is cross-entropy at each position. The model that results can **generate** text, token by token.

## Fill in the Blank

BERT, from Devlin and colleagues, picks 15 percent of the token positions. For each chosen position, 80 percent of the time the token is replaced by a special mask, 10 percent by a random token and 10 percent left unchanged, and the model predicts the original. Because attention looks both ways, context on the right helps as much as on the left.

How much does the right context add? We tested counting models on this site's text: guessing a hidden word from the word before, or from the words on both sides:

| Context Used | Words Guessed Correctly |
| --- | --- |
| Always the most common word | 6.1% |
| The word before | 14.6% |
| The words before and after | 20.6% |

Seeing both sides helps a lot, even for counting. It is why masked models make strong representations for classification and tagging. They don't generate left to right naturally, since they were not trained to continue.

## Other Objectives

- **Corrupt and restore**: T5 removes spans and asks for them back, using an encoder-decoder
- **Fill-in-the-middle** for code: rearrange text so a causal model learns to fill a gap

## Why It Works

To predict well, a model must pick up grammar, facts, styles and some reasoning patterns, since all of them help guess the next piece. The labels are free and the signal is dense: every token is a lesson. Scale then matters, as [Scaling Laws](/data-ai/scaling-laws) describes.

## What Pretraining Is Not

A pretrained model continues text. Asked a question, it may continue with more questions, because that is what such text often looks like. Turning it into an assistant takes further training, the topic of [Supervised Fine-Tuning and Instruction Tuning](/data-ai/sft).

## Key Points

- Pretraining uses the text itself as labels
- Autoregressive training predicts the next token at every position and yields a generator
- BERT masks 15 percent of positions and predicts them from both sides
- On our counting test, using both sides raised correct guesses from 14.6 to 20.6 percent
- <u>Choose the objective by whether you need generation or understanding</u>
