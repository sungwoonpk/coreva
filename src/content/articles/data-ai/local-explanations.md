> A **local explanation** says why the model gave one particular prediction. **LIME** fits a small interpretable model to the black box's behavior near that one input. **SHAP** splits the prediction among the inputs using Shapley values from game theory, so that the shares add up exactly. Both depend on choices about what the "absence" of an input means, and both can be noisy or misleading when those choices are careless.

A seller asks why the app suggested $6.60 for a book they paid $51 for. A global explanation, such as [Feature Importance and Partial Dependence](/data-ai/global-explanations), says new edition and age matter across the board, which doesn't answer this seller. They need an explanation of this listing, and two methods dominate: LIME and SHAP.

## The Listing

One test listing: a book with a list price of $51, age 5.1 years, condition 3 and subject 3, for which a newer edition exists. The model suggests $6.60. An average listing gets 17.2 dollars on the same list price, which is the baseline the explanation compares against.

## Shapley Values

The Shapley value comes from cooperative game theory, which asks how to share a team's payoff fairly among its members. Treat each input as a player and the prediction as the payoff. The value for an input is its average contribution over all the orders in which inputs could be added to the prediction.

Lundberg and Lee's SHAP assigns each feature an importance value for a particular prediction, and they show it is the unique solution in a class of additive measures with desirable properties, unifying six existing methods.

"Adding an input" needs a definition of what the model sees when an input is absent. A common choice fills absent inputs with values from a background set of real listings. We used 100 background listings and computed the exact values over the six inputs: list price, age, condition, subject, new edition and season. Six inputs have only 64 combinations, so no approximation was needed.

| Input | Shapley Value, in Log of the Price Share | Multiplies the Price By |
| --- | --- | --- |
| New edition exists | −0.679 | 0.51 |
| Age 5.1 years | −0.230 | 0.79 |
| Subject | −0.134 | 0.87 |
| Season | +0.062 | 1.06 |
| Condition 3 | +0.022 | 1.02 |
| List price | −0.005 | 1.00 |
| Total | −0.964 | 0.38 |

The model works on the log of the price share, so contributions add up in logs and multiply in dollars. The baseline of $17.20 times 0.38 gives the suggested $6.60. The values sum exactly to the gap between this prediction and the baseline, a property called **local accuracy**, which makes the explanation easy to audit.

A sentence for the seller writes itself: the largest factor is that a newer edition exists, which roughly halves the price, followed by the book's age.

## LIME

LIME, from Ribeiro, Singh and Guestrin, explains a prediction by learning an interpretable model locally around it. It makes many variations of the listing, asks the black box about each, weights them by closeness to the real listing and fits a simple linear model to the answers. The simple model's weights are the explanation.

We built a simplified version, not the published package: it randomly keeps each of the six inputs from this listing or replaces it with a value from a background listing, queries the model, and fits a weighted ridge regression. We ran it with different random seeds on the same listing.

| Samples per Explanation | Weight on New Edition, Mean of 30 Runs | Spread Between Runs |
| --- | --- | --- |
| 50 | −0.585 | 0.095 |
| 200 | −0.662 | 0.047 |
| 1,000 | −0.665 | 0.024 |

For this listing the new edition input dominated, so every run named it first. The weight converged toward the exact Shapley value of −0.679, and the noise shrank as samples grew. A more telling test uses 40 random listings, where the top input is sometimes only slightly bigger than the second. Here, 40% of listings had a top input less than 1.5 times the second.

| Samples per Explanation | LIME Top Input Matches Exact Shapley Top | Two LIME Runs Name the Same Top Input |
| --- | --- | --- |
| 50 | 53% | 50% |
| 200 | 93% | 88% |
| 1,000 | 93% | 95% |

With 50 samples, the "top reason" was a coin flip. With 200 or more it settled. A real explanation tool needs enough samples, and an explanation shown to a customer should be checked for stability across runs.

## Choices That Change the Answer

| Choice | Effect |
| --- | --- |
| Background data | Explanations are relative to it. "Compared with an average listing" is not "compared with a book of the same subject" |
| Absent inputs filled independently | Creates combinations that don't occur in real data, such as a brand new book with an old edition |
| Correlated inputs | Credit is split in ways that depend on the method |
| Units | Contributions in logs, probabilities or dollars tell different stories |
| What is explained | The model's raw score or the final product output |

Kumar, Venkatasubramanian, Scheidegger and Friedler argue that mathematical problems arise when Shapley values are used for feature importance, that fixes need further complexity such as causal reasoning, and that Shapley values do not provide explanations suited to human-centric goals. The last point matters in practice: a table of contributions answers "how did the model compute this", and a seller usually wants "what can I do about it", which [Counterfactual Explanations](/data-ai/counterfactuals) address.

## Practical Use

- Fix the background data deliberately and write it next to the explanation
- Report contributions in a unit the reader understands, and say what they are relative to
- For sampling methods, repeat and check stability before showing one result
- Use local explanations to debug single cases and to check a model's reasoning on important examples, not as proof of its internals

## Key Points

- A local explanation covers one prediction, and Shapley values split it exactly among the inputs
- In our example the new edition input halved the suggested price, and the shares multiplied to the total
- <u>A sampling-based explanation can be unstable: with 50 samples its top reason matched the exact answer only 53% of the time</u>
- Results depend on the background data, how absence is defined and correlated inputs
- A contribution table says how the model computed a result, not what the person can change
