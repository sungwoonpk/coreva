> **Differential privacy** is a mathematical promise about a computation: whether or not any one person's data is included, the output's probability distribution changes by at most a small, stated factor. The promise is kept by adding calibrated random noise. It protects each person against the attacks of [Memorization and Privacy Attacks](/data-ai/privacy-attacks), and it costs accuracy, which falls hardest on small datasets.

Removing names from a table is not enough, since patterns in what remains can point back to people. Differential privacy takes a different route: it limits what the output can reveal about any individual, regardless of what the attacker already knows. This page states the definition, shows the main tools on the textbook app's data, and measures the price.

## The Definition

Dwork and Roth define it as follows. A randomized algorithm M is (ε, δ)-differentially private if, for every set of outputs S and every pair of datasets x and y that differ in one person's record,

Pr[M(x) ∈ S] ≤ exp(ε) × Pr[M(y) ∈ S] + δ.

When δ is zero we say M is ε-differentially private. The probability is over the algorithm's own randomness.

Read it as a bet: an observer looking at the output cannot tell much better than chance whether your record was in the data, and ε controls how much better. A small ε, like 0.1, means the output is almost the same either way. A large ε, like 10, means it can differ a lot.

δ is a small allowance for the guarantee failing, and it should be far smaller than one over the number of people.

Some properties of this definition make it practical.

- **Composition.** The guarantees add up: two ε-private analyses are 2ε-private together. Dwork and Roth summarize it as the epsilons and the deltas add up. A privacy budget is spent query by query
- **Group privacy.** For a group of k people the guarantee weakens linearly, to kε
- **Post-processing.** Whatever is done with a private output afterward doesn't weaken the guarantee
- **No assumptions about the attacker.** The bound holds whatever other data they have

## The Laplace Mechanism

The basic tool answers a numeric query by adding noise whose size is set by the **sensitivity**, the most that one person can change the answer. For a count, one person changes it by 1. For the average price of listings capped at $100 and computed over n listings, one listing can change it by at most 100 / n. Adding noise drawn from the Laplace distribution with scale sensitivity / ε gives ε-differential privacy.

We simulated the average sold price per subject with prices capped at $100, repeating each setting 2,000 times, and recorded the typical size of the noise.

| Listings in the Average | Noise at ε = 0.1 | ε = 1 | ε = 10 | For Comparison: Ordinary Sampling Error of the Average |
| --- | --- | --- | --- | --- |
| 50 | $14.32 | $1.35 | $0.14 | about $3 |
| 500 | $1.51 | $0.14 | $0.01 | about $1 |
| 5,000 | $0.14 | $0.01 | $0.00 | about $0.30 |

The noise shrinks with the number of people, because one person's share of the average shrinks.

With 5,000 listings, even ε = 0.1 adds less noise than ordinary sampling error. With 50 listings, strong privacy at ε = 0.1 swamps the answer: $14 of noise on an average of about $35. Differential privacy is nearly free for large groups and prohibitive for small ones. A published statistic about a group of 5 sellers is the case it protects most and serves least.

## Randomized Response

The noise can also be added by each person before sending data, called the local model, which needs no trusted collector. In **randomized response**, each seller answers a yes-or-no question truthfully with some probability and otherwise answers with a coin flip. We asked 1,000 sellers whether they had ever posted a listing they later regretted, with a true yes share of 30%.

| Chance of Answering Truthfully, Else a Coin Flip | ε | Spread of the Estimate, 1,000 Sellers | 10,000 Sellers | Without Any Noise, for 1,000 and 10,000 |
| --- | --- | --- | --- | --- |
| 50% | 1.10 | 3.1 points | 1.0 point | 1.5 and 0.5 points |
| 75% | 1.95 | 2.0 points | 0.6 points | 1.5 and 0.5 points |

Each person's answer is deniable, since a "yes" may be a coin flip, and the overall rate can still be estimated by correcting for the known noise. The price is a spread about two times larger at ε = 1.1 than without the noise. Local privacy costs more accuracy than central privacy at the same ε because noise is added once per person and not once overall.

## Private Model Training

Abadi and colleagues showed how to train neural networks with non-convex objectives under a modest privacy budget, with an algorithm now called DP-SGD. Each step does three things: compute each example's gradient separately, clip each to a maximum length C so no example can dominate, and add Gaussian noise to the sum before updating the model. An accountant tracks how ε grows over steps.

We trained a logistic regression for "will this listing sell within two weeks" with clipping at 1, a random 1% of examples per step, 500 steps and δ = 10⁻⁵. ε was computed with Google's open-source dp-accounting library. The non-private model scored 76.65%.

| Noise Multiplier | ε | Accuracy With 20,000 Training Examples |
| --- | --- | --- |
| 0.5 | 12.1 | 76.5% |
| 1.0 | 1.65 | 76.5% |
| 2.0 | 0.48 | 76.6% |
| 4.0 | 0.21 | 76.5% |
| 8.0 | 0.10 | 76.3% |

With 20,000 examples and a model of 12 inputs, even ε = 0.1 cost almost nothing. The model has few parameters and each example's influence is tiny. Repeating with 2,000 examples, a 5% sample per step and 200 steps:

| Noise Multiplier | ε | Accuracy With 2,000 Training Examples |
| --- | --- | --- |
| 1.0 | 5.37 | 71.5% |
| 2.0 | 1.72 | 71.4% |

The non-private model scored 76.75%, so privacy cost about 5 points, even at a loose ε of 5. The same mechanism gives a very different price on 10 times less data. Large neural networks have many more parameters, which makes noise more costly, so their private accuracy loss is typically larger than in this small example.

## Choosing and Reporting ε

There is no universal right ε. Values below 1 are commonly described as strong, and values of 10 or more as weak guarantees that may still blunt practical attacks. Several practices help:

- State ε, δ, the unit of privacy, such as one listing or one seller, and what the guarantee covers. A guarantee per listing doesn't protect a seller with 200 listings as much as one with a single listing
- Count every use of the data, including tuning, since the budget is shared. Our ε values cover one training run only
- Combine with the other defenses of [Memorization and Privacy Attacks](/data-ai/privacy-attacks), and test with attacks
- Plan the accuracy cost on small subgroups, which noise hurts first. [Evaluating Beyond Averages](/data-ai/slice-evaluation) applies here as well

## Key Points

- Differential privacy bounds how much any one person's data can change the output, using calibrated noise
- Noise scales with sensitivity divided by ε, so large groups cost little and small groups cost a lot
- <u>With 20,000 examples, private training at ε = 0.1 lost 0.4 points, and with 2,000 examples at ε = 5 it lost about 5</u>
- Guarantees compose, so every analysis spends a shared privacy budget
- Report ε, δ, the unit protected and what was counted
