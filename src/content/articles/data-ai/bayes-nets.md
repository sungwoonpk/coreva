> A **Bayesian network** is a directed graph whose nodes are variables and whose arrows say which variables directly depend on which, with a table of probabilities at each node. It stores a large joint distribution compactly, and it reasons both ways, from causes to effects and from effects back to causes. Evidence for one explanation can make another less likely, which is called explaining away.

[Logic and Knowledge Representation](/data-ai/logic-kr) could say only true or false. The world says probably. [Joint Distributions and Independence](/data-ai/joint-independence) showed that a joint distribution over many variables is too big to write down, and that independence shrinks it. A Bayesian network is a way of writing down exactly which independences you assume.

## The Network

A listing can be a scam or not. Its book can be damaged or not. A scam is more likely from a new account and more likely to be priced low. A damaged book also tends to be priced low. Scams draw buyer reports, and photos show damage.

<figure class="diagram">
<div class="flow">
<div class="node hl">Scam</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">New account, Low price, Buyer report</div>
</div>
<div class="flow">
<div class="node hl">Damaged</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Low price, Photos show damage</div>
</div>
<figcaption>Arrows point from cause to effect. Low price has two parents, Scam and Damaged</figcaption>
</figure>

| Variable | Its Parents | Probability Used |
| --- | --- | --- |
| Scam (S) | None | P(S) = 0.05 |
| Damaged (D) | None | P(D) = 0.15 |
| New account (N) | S | 0.6 if scam, 0.2 if not |
| Low price (L) | S, D | 0.08 neither, 0.75 scam only, 0.7 damaged only, 0.9 both |
| Buyer report (R) | S | 0.4 if scam, 0.02 if not |
| Photos show damage (F) | D | 0.8 if damaged, 0.05 if not |

The joint distribution is the product of each variable's probability given its parents. A full table for six yes-or-no variables needs 63 numbers, and the network needs 12. With dozens of variables the difference is between impossible and routine.

## Asking Questions

To answer a question such as "how likely is a scam given a low price?", sum the joint probability over all unknown variables and rescale. We computed these exactly.

| What We Observe | P(Scam) | P(Damaged) |
| --- | --- | --- |
| Nothing | 0.05 | 0.15 |
| Low price | 0.19 | 0.53 |
| Low price and photos show damage | 0.08 | 0.95 |
| Low price and photos show none | 0.28 | 0.19 |
| Low price and new account | 0.41 | 0.43 |
| Low price, new account and a report | 0.93 | 0.20 |
| Low price, new account and damage photos | 0.20 | 0.92 |

A low price alone raises the chance of a scam from 5% to 19%, and the chance of damage from 15% to 53%. Now add photos of damage: the chance of a scam falls back to 8%. The damage explains the low price, so the scam is less needed as an explanation. This is **explaining away**.

## Independence and the Graph

Without evidence, Scam and Damaged are independent: knowing a listing is a scam leaves the chance of damage at 15%. Once the price is known, they are linked: given a low price, learning that it is a scam drops the chance of damage from 53% to 18%. Two causes of a common effect become dependent when the effect is observed.

Three patterns of arrows decide such questions, and **d-separation** combines them along every path:

| Pattern | Without Observing the Middle | With the Middle Observed |
| --- | --- | --- |
| Chain, X to Y to Z | X and Z dependent | Independent |
| Common cause, X from Y to Z | Dependent | Independent |
| Common effect, X to Y from Z | Independent | Dependent, also when a descendant of Y is observed |

An arrow doesn't have to mean cause, though modeling causes usually gives the smallest and most natural graph. The graph asserts independences, and the same independences can be drawn in more than one way.

## Doing the Sums

Exact inference by enumeration is exponential. **Variable elimination** sums out variables one at a time, reusing intermediate results, and its cost depends heavily on the order. Finding the best order is NP-hard, and for many questions exact inference is NP-hard in general. Networks with a simple shape are fast.

When exact is too slow, we sample. **Rejection sampling** draws complete worlds and discards those that disagree with the evidence. **Likelihood weighting** fixes the evidence variables to their observed values and weights each sample by how probable that evidence was. For P(Scam given low price and a report), exactly 0.825, we measured the average error over 300 repeats:

| Samples | Rejection Sampling Error | Samples Kept, Average | Likelihood Weighting Error |
| --- | --- | --- | --- |
| 100 | 0.310 | 1.9 | 0.076 |
| 1,000 | 0.071 | 18 | 0.018 |
| 10,000 | 0.022 | 187 | 0.005 |

Rejection sampling threw away more than 98% of its samples, because a low price with a report is rare, and was four times less accurate. Likelihood weighting uses every sample. Other methods, such as Gibbs sampling, walk through assignments one variable at a time, as in [Bayesian Inference](/data-ai/bayesian-inference) for continuous problems.

## Learning and Limits

Probabilities can be estimated from counts in data, as in [Maximum Likelihood Estimation](/data-ai/mle). Learning the graph itself is much harder. A network is only as good as its arrows and tables, and an omitted cause produces confident wrong answers. [Naive Bayes](/data-ai/naive-bayes) is the simplest case, with one cause and independent effects. Causal reading of arrows needs more than data, as in [Causal Inference from Observational Data](/data-ai/causal-inference).

## Key Points

- A Bayesian network is a graph of direct dependencies with a table at each node
- It stores the joint distribution compactly, here 12 numbers instead of 63
- <u>Evidence for one cause can lower the probability of another, as damage photos cut the scam probability from 19% to 8%</u>
- Two causes of a common effect become dependent once that effect is observed
- Exact inference can be hard, and likelihood weighting is far better than discarding samples when evidence is rare
