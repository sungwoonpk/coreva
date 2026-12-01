> **Scaling laws** are empirical curves: as parameters, data and compute grow, a language model's loss falls as a power law. They help decide how big a model and how much data a compute budget should buy. The exact constants depend on the fit, and one widely quoted fit was later found not to reproduce.

Training a large model is expensive and can be done only once. A law that predicts the result from small runs is worth a great deal.

## Power Laws

Kaplan and colleagues found that loss falls as a power of model size, dataset size and compute, over many orders of magnitude, with trends such as L(N) proportional to N to the power −0.076 for parameters. A small exponent means each tenfold increase buys a steady, modest improvement.

We saw a small version with a counting model on this site's text:

| Training Tokens | Held-Out Perplexity |
| --- | --- |
| 19,694 | 662 |
| 60,665 | 480 |
| 179,871 | 343 |
| 606,320 | 248 |

Each tripling of data cut the perplexity by a similar proportion, which is what a power law looks like.

## Compute-Optimal Training

Hoffmann and colleagues, in the Chinchilla paper, trained over 400 models and concluded that large models were undertrained: for a compute budget, parameters and tokens should grow equally. Their 70 billion parameter model was trained on 1.4 trillion tokens, about **20 tokens per parameter**.

They fitted a formula, L = E + A/N^α + B/D^β, and published E = 1.69, A = 406.4, B = 410.7, α = 0.34 and β = 0.28. We plugged it in for a budget the size of their Gopher comparison, using compute = 6 × N × D:

| Constants | Optimal Parameters | Optimal Tokens | Tokens per Parameter |
| --- | --- | --- | --- |
| Published, rounded | 30 billion | 2.8 trillion | about 91 |
| Refit by a replication | 68 billion | 1.25 trillion | about 19 |

The published formula does not give the paper's own 20 rule. A 2024 replication, by Besiroglu and colleagues, found that the rounded constants don't fit the data well and that the optimizer had stopped early, and their refit agrees with the paper's other methods, about 26 tokens per parameter by their estimate. The lesson reaches beyond this paper: **check a quoted formula before using it**.

## Caveats

- **Data quality** matters, and the laws assume a given data mix
- **Inference cost** changes the optimum: a smaller model trained longer is cheaper to serve
- Fits come from a range of sizes, and extrapolating far beyond it is a guess
- Loss is not capability: some abilities look sudden. Schaeffer and colleagues argue that many apparent "emergent abilities" come from the choice of metric, and smooth metrics show smooth gains
- Data may run out before compute does

## Using Them

Run a few small models, fit the curve, extrapolate cautiously and verify with a mid-sized run before the large one.

## Key Points

- Loss falls as a power law in parameters, data and compute
- Chinchilla concluded that tokens and parameters should grow together, about 20 tokens per parameter
- The paper's rounded formula gave about 91 for a large budget, and a replication's refit about 19
- Inference cost, data quality and extrapolation limit the laws
- <u>Treat a scaling law as an empirical fit and verify it before spending on it</u>
