> A language model outputs a probability for every possible next token, and **decoding** decides which one to take. Always taking the most likely one often loops. **Temperature**, **top-k** and **top-p** sampling reshape the distribution to trade predictability against variety.

The same model can sound dull, wild or sensible depending only on how tokens are picked.

## The Options

| Method | Rule |
| --- | --- |
| Greedy | Take the most probable token |
| Beam search | Keep the best few partial sequences |
| Temperature T | Raise probabilities to the power 1/T and rescale: below 1 sharpens, above 1 flattens |
| Top-k | Sample from the k most probable |
| Top-p, or nucleus | Sample from the smallest set of tokens whose probability adds to p |

## What Happens in Practice

We took the interpolated trigram model of [Language Modeling and Perplexity](/data-ai/language-modeling), trained on this site's text, and generated 200 words from "the model", ten times per setting. We counted repeated runs of four words and the share of distinct words:

| Setting | Repeated 4-Word Runs | Distinct Words |
| --- | --- | --- |
| Greedy | 96.0% | 3.5% |
| Temperature 0.5 | 2.7% | 40.0% |
| Top-k 10 | 1.4% | 41.4% |
| Top-p 0.9 | 0.1% | 57.3% |
| Temperature 1.0 | 0.1% | 60.0% |
| Temperature 2.0 | 0.0% | 70.5% |

Greedy fell into a loop at once: "the model, and the same idea as the same idea as the same idea". Sampling breaks the loop. 

At temperature 2 the words rarely repeat and the text stops making sense: "otherwise than the one dns such to 5 of the network". None of these samples reads well, since a trigram sees only two words back. The settings control the style of the randomness, and the model decides the quality.

## Why Greedy Fails

Holtzman and colleagues showed that maximizing probability, with greedy or beam search, leads large language models into bland and repetitive text, and proposed nucleus sampling, which cuts off the unreliable tail while keeping the choice among plausible words.

## Choosing

- **Facts, code and structured output**: low temperature or greedy, where one right answer exists
- **Writing and brainstorming**: moderate temperature with top-p
- **Translation and summarization** with a strong model: beam search can help
- Penalties on repetition and stop sequences are common extras
- **Reproducibility**: fix the seed, and note that even temperature 0 may not be deterministic on some hardware and services

Sampling several answers and comparing them is a way to estimate uncertainty and to vote, which [Chain of Thought and Reasoning](/data-ai/chain-of-thought) uses.

## Key Points

- Decoding picks tokens from the model's distribution, and the choice changes the output greatly
- Greedy decoding repeated 96 percent of four-word runs on our model
- Temperature, top-k and top-p restrict or reshape the sampling
- Low randomness suits tasks with a right answer, and more suits open writing
- <u>Tune decoding for the task, and don't expect it to fix a weak model</u>
