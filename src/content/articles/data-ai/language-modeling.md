> A **language model** assigns a probability to each next token given the ones before. Multiplying them gives the probability of a text, and **perplexity** turns that into a score: how many equally likely choices the model is effectively choosing among. Counting n-grams works only with smoothing, and it shares nothing between similar histories, which is why neural models took over.

Predicting the next word sounds modest. A model that does it well must know grammar, facts and some reasoning, which is why this one task underlies today's large models.

## The Chain Rule

The probability of a sentence is a product of conditional probabilities, one for each token given all before it. An **n-gram** model shortens the history to the last n − 1 tokens and estimates the probabilities by counting.

## Perplexity

For a test text of N tokens, the perplexity is exp of the average negative log probability. It is the quantity of [Cross-Entropy and KL Divergence](/data-ai/cross-entropy-kl) in disguise. A uniform model over our vocabulary of 8,657 words has perplexity 8,657. Lower is better.

## Zero Counts

We trained on 606,320 words of this site's articles, as they were when this page was written, and tested on 69,276:

| n | No Smoothing | Add 0.1 to Every Count | Interpolated |
| --- | --- | --- | --- |
| 1 | 559 | 559 | 559 |
| 2 | infinite | 458 | 238 |
| 3 | infinite | 2,514 | 204 |
| 4 | infinite | 6,109 | 206 |
| 5 | infinite | 7,752 | 208 |

Without smoothing, any sequence never seen gets probability 0, so perplexity is infinite. At n = 5, nearly every test token has an unseen history. Adding a small constant fixes the zeros and, for long histories, spreads so much probability over unseen words that it is worse than a unigram.

**Interpolation**, mixing the long history with shorter ones according to how much evidence each has, works: a trigram reaches 204. Beyond three words more history adds nothing on this small corpus, because the histories are too sparse.

## Why Neural Models

Counting treats every history as unrelated. "The cache stores" and "the buffer holds" share nothing. A neural model shares parameters, using vectors where similar words behave similarly, and can look back much further, as in [Recurrent Neural Networks](/data-ai/rnns) and [The Transformer Architecture](/data-ai/transformer-architecture). Its training objective is still the same: minimize cross-entropy of the next token.

## Reading the Number

- Compare perplexity only with the **same tokenizer and test set**: a different tokenizer changes the number of tokens
- It measures fit to text, and not truthfulness or usefulness
- Leakage between training and test text lowers it falsely, the concern of [Data Leakage](/data-ai/data-leakage)
- Bits per token, log₂ of the perplexity, is the same quantity

## Key Points

- A language model gives a probability to each next token, and a text's probability is their product
- Perplexity is the exponential of the average cross-entropy, lower being better
- Unsmoothed n-grams gave infinite perplexity, and interpolation reached 204 with a trigram
- Longer histories didn't help counting models on a small corpus
- <u>Compare perplexity only under the same tokenizer and data</u>
