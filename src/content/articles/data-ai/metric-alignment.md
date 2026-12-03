> A **proxy metric** is the number a model is trained and judged on, and the **goal** is what the product is for. They are never exactly the same, and the gap widens the harder the proxy is optimized. Aligning them means choosing the measure from the goal, checking that a better score really gives a better outcome, and watching for the point where it stops.

[Framing a Problem for Machine Learning](/data-ai/framing-problems) chose an average dollar error for the price suggestion. That measure is easy to compute and sounds right. This page asks whether a model with a lower error actually helps sellers more, which is a different question that the offline score can't answer on its own.

## Two Metrics, Two Winners

The app's goal is that sellers earn money and sell their books quickly.

In a simulation of 1,200 listings from months the model had not seen, we let the suggested asking price be the model's estimate times a shift, and measured both the dollar error and what happens to the listing. A book sells within two weeks with a probability that falls as the asking price rises above its fair value. That curve is our assumption, written into the simulation, and not a measurement of real sellers.

| Suggested Price = Estimate Times | Average Error | Sells Within 14 Days | Expected Revenue per Listing in 14 Days |
| --- | --- | --- | --- |
| 0.80 | $6.97 | 95.9% | $23.59 |
| 0.90 | $4.65 | 87.4% | $24.27 |
| 1.00 | $3.26 | 73.7% | $22.83 |
| 1.05 | $3.17 | 64.2% | $20.92 |
| 1.15 | $4.48 | 39.3% | $14.00 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Expected revenue per listing in 14 days for five price shifts">
<div class="hbar"><span>Times 0.80</span><span class="track"><span class="fill" style="--w: 97%"></span></span><span class="value">$23.59</span></div>
<div class="hbar peak"><span>Times 0.90</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">$24.27</span></div>
<div class="hbar"><span>Times 1.00</span><span class="track"><span class="fill" style="--w: 94%"></span></span><span class="value">$22.83</span></div>
<div class="hbar"><span>Times 1.05</span><span class="track"><span class="fill" style="--w: 86%"></span></span><span class="value">$20.92</span></div>
<div class="hbar"><span>Times 1.15</span><span class="track"><span class="fill" style="--w: 58%"></span></span><span class="value">$14.00</span></div>
</div>
<figcaption>The best error is at 1.05, and the best revenue within two weeks is at 0.90</figcaption>
</figure>

By the error metric the best suggestion is the one around 1.05 times the estimate, with an error of $3.17. By the goal it is the one at 0.90, which has an error nearly half again as large but sells 87% of books in two weeks instead of 64%. 

Both are correct answers to their own questions. The error metric asks for the closest guess. The goal asks for a price that is slightly low, because a book that sells is worth more than a book that waits.

## Why the Gap Appears

The metric measures the model's output against a past label. The goal depends on what people do with the output, and the output changes what they do. Closer to the truth is not the same as better to act on. Three common causes:

- **The metric is symmetric and the goal isn't.** A suggestion that is $5 too high costs a sale, and one that is $5 too low costs a few dollars
- **The label is a proxy.** Past sold prices describe books that sold, and the books that sat unsold are missing from the data
- **The metric averages over cases that matter differently.** A $2 miss on a $15 paperback and on a $200 textbook count the same

## Goodhart's Law

When a measure becomes a target, it stops being a good measure, a saying known as Goodhart's law.

Manheim and Garrabrant separate it into several failure modes and argue that the damage depends on how much optimization pressure is applied to the proxy. A model trained directly on a proxy applies a great deal. [Reinforcement Learning from Human Feedback](/data-ai/rlhf) showed the same effect with a learned reward: the proxy score kept rising after the true value had started to fall.

## Making Them Line Up

| Step | In the App |
| --- | --- |
| Name the goal as a number the business already tracks | Revenue per listing within two weeks, share of books sold |
| Pick the model metric that is nearest to it | Error that counts a too-high suggestion as worse than a too-low one |
| Check the link on real outcomes | Does a lower offline error go with a higher sell rate? |
| Add guardrail metrics | Sellers who edit the suggestion by more than $10, complaints, a minimum sell rate |
| Revisit when the product changes | The link holds only while the sellers' behavior holds |

Zinkevich's "Rules of Machine Learning" advises a simple, observable and attributable metric for the first objective, and another rule in the guide warns against adding features once misaligned objectives are the real problem. That is the right order: pick something measurable, then keep checking that it still points the right way.

The final check is a live experiment. An offline score estimates what would happen, and only a controlled comparison of the old and new suggestion shows what does happen, as in [Controlled Experiments and A/B Tests](/data-ai/ab-testing). In our case the experiment would compare two groups of sellers, one shown the 1.05 suggestion and one the 0.90 suggestion, and compare their sales.

## Key Points

- A model metric measures closeness to a past label, and the goal measures what happens after people act on the output
- In our simulation the lowest error and the highest two-week revenue were at different suggestions, 1.05 and 0.90 times the estimate
- <u>Choose the metric from the goal and then check the link on real outcomes</u>
- Optimizing a proxy harder makes the gap larger, which is Goodhart's law
- Track guardrail metrics beside the main one, and confirm with a live experiment
