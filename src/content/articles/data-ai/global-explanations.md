> A **global explanation** describes what a model relies on across all its predictions. **Permutation importance** shuffles one input and measures how much the model's error rises. **Partial dependence** shows the average prediction as one input is varied. They are quick and useful, and they mislead when inputs are correlated, when an average hides different groups, or when what you shuffle isn't what the product outputs.

[Inherently Interpretable Models](/data-ai/interpretable-models) read a model off its structure. For a model with no readable structure, such as boosted trees, we ask questions from outside: which inputs does it lean on, and how does its output move when an input changes? This page answers both for the price model and shows where each answer goes wrong.

## Permutation Importance

The idea is simple. Take the test set, shuffle one input column so that it carries no information about each row, and measure how much worse the model gets. A big rise means the model relied on that input. We did this for the boosted tree price model on 1,200 later listings, averaged over five shuffles.

<figure class="chart">
<div class="hbars" role="img" aria-label="Added average error when each input is shuffled">
<div class="hbar peak"><span>New edition exists</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">$6.61</span></div>
<div class="hbar"><span>Age</span><span class="track"><span class="fill" style="--w: 77%"></span></span><span class="value">$5.07</span></div>
<div class="hbar"><span>Subject, all six columns together</span><span class="track"><span class="fill" style="--w: 27%"></span></span><span class="value">$1.78</span></div>
<div class="hbar"><span>Condition</span><span class="track"><span class="fill" style="--w: 23%"></span></span><span class="value">$1.49</span></div>
<div class="hbar"><span>Season</span><span class="track"><span class="fill" style="--w: 7%"></span></span><span class="value">$0.47</span></div>
<div class="hbar"><span>List price</span><span class="track"><span class="fill" style="--w: 0.3%"></span></span><span class="value">$0.02</span></div>
</div>
<figcaption>Dollars of average error added when an input is shuffled. The baseline error is $3.30</figcaption>
</figure>

Three things in this chart need care.

**Grouped inputs.** Subject enters the model as six on and off columns. Shuffled one at a time, the biggest was $0.97 and most were under $0.50. Shuffled together, subject cost $1.78. Always shuffle the columns that carry one idea together.

**List price looks useless.** It scores $0.02, yet a book's suggested price is almost proportional to its list price. The reason is how the model is built: it predicts the sold share of the list price, and the list price multiplies the prediction afterward. Shuffling the model's input column leaves that multiplication alone. Importance describes the function you shuffle, not the product. Say which function you mean.

**Which data.** Shuffling on training data shows what the model uses, and on held-out data shows what helps it generalize. A feature a model has memorized can look important on training data and useless on test data.

## Correlated Inputs

When two inputs carry the same information, shuffling one leaves the other to cover. We added a noisy copy of age, with a spread of 0.3 years, and retrained.

| Shuffled | Added Error |
| --- | --- |
| Age alone, in the model without the copy | $5.07 |
| Age alone, with the copy present | $4.33 |
| The copy alone | $0.08 |
| Age and its copy together | $5.05 |

The copy looked nearly worthless at $0.08, though the model could just as well have used it. Together, the pair is worth $5.05. In a model with many overlapping inputs, such as five measures of the same market, each can look unimportant while the group matters a great deal. The remedy is to group correlated inputs, or to say plainly that individual importances aren't additive.

## How Stable Is It

We retrained the model on 30 bootstrap resamples of the training data. Their errors ranged from $3.25 to $3.45, so they are all reasonable models. 

The rank order of importances agreed closely: the average rank correlation between pairs of models was 0.98, and the lowest was 0.95. New edition was always first and age always second. Importance of the small inputs moved around more, such as list price between ranks 9 and 11.

Fisher, Rudin and Dominici turn this into a method, **model class reliance**, which reports the range of an input's importance across all models in a class that perform well. A narrow range, like ours for the top inputs, is a sign the ranking reflects the data and not the luck of one training run.

## Partial Dependence and ICE

A **partial dependence plot** answers: if every listing's age were set to a given value, what would the average suggested price be? For each age, we set every test listing to that age and averaged the model's price.

| Age Set To | 0 | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- |
| Average Suggested Price | $40.80 | $34.40 | $27.70 | $22.00 | $16.90 |

The curve falls steadily with age, which is easy to read. Two caveats.

First, an average hides groups. At age 6 the average was $22.00. For books with a newer edition it was $11.50, and for the rest $26.10. **Individual conditional expectation** (ICE) plots draw one curve per listing, and they would show two clusters where the average shows one line. When curves differ in shape, the average describes none of them.

Second, setting age to 6 for every listing builds combinations the world may not contain, such as a new, perfect-condition book whose edition is six years old. The real listings with age near 6 sold for $19.20 on average, compared with the plot's $22.00. Partial dependence trusts the model on cases it has hardly seen. Accumulated local effects plots, which compare only nearby values, were designed to reduce this problem.

## What To Do

| Question | Tool | Watch For |
| --- | --- | --- |
| What does the model lean on? | Permutation importance on held-out data, with groups | Correlated inputs share credit |
| How does the output move with an input? | Partial dependence plus ICE | Averages hiding clusters, unlikely combinations |
| Is the ranking stable? | Repeat on resamples or several models | A wide range means don't trust the order |
| Does the story match the domain? | Show it to someone who knows the subject | A surprising top input, like the badge in [Why Interpretability Matters](/data-ai/why-interpretability) |

A global explanation is a hypothesis about the model, to be checked against its errors with [Error Analysis](/data-ai/error-analysis), not a proof of how it works.

## Key Points

- Permutation importance measures how much error rises when an input is shuffled, so shuffle on held-out data and shuffle grouped inputs together
- It explains the function you shuffle, and our list price scored $0.02 though prices scale with it
- <u>Correlated inputs share credit, and a copy of age scored $0.08 while the pair was worth $5.05</u>
- Partial dependence averages over groups and over unlikely combinations, so pair it with ICE curves
- Repeat on resamples to see if the ranking holds
