> A recommender is evaluated on data that earlier recommendations and popularity shaped, so offline scores can mislead. Better tests rank over the whole catalog, correct for what people were shown, and finish with a live experiment. Left alone, a system that learns from its own recommendations narrows what people see, so exploration and monitoring of variety belong in the design.

[Implicit Feedback and Ranking Losses](/data-ai/implicit-feedback) compared methods by recall on held-out interactions. That number answers "can the model guess what happened?" It doesn't answer "would students be better off?" This page shows three ways the gap appears and what to do about each.

## Metrics

| Metric | What It Measures |
| --- | --- |
| Precision at k | Share of the top k that the user chose |
| Recall at k | Share of the user's chosen items found in the top k |
| NDCG at k | Like recall, but a hit higher up counts more |
| AUC | Chance a chosen item ranks above an unchosen one |
| Coverage and diversity | How much of the catalog appears in recommendations, and how alike the items are |

## What the Log Can't See

Our simulator knows each student's true taste for every book, which a real app never does. We compared each model's offline recall with the average true rating of the books in its top 20.

| Model | Offline Recall at 20 | Average True Rating of Its Top 20 |
| --- | --- | --- |
| Popularity | 0.201 | 3.32 |
| Item co-occurrence | 0.215 | 3.48 |
| Weighted ALS | 0.225 | 3.83 |
| BPR | 0.230 | 3.81 |
| A random student and book pair, for reference | | 3.38 |
| The best possible 20 books | | 4.89 |

Popularity's recall was close behind the others, yet the books it recommended were liked **less** than a random pick, 3.32 against 3.38. The held-out data are themselves drawn from what students saw, which favors popular books. Offline recall rewards predicting exposure as much as taste.

## Correcting for What Was Shown

The ratings we observe are not a random sample. Schnabel and colleagues note that most data for evaluating and training recommenders is subject to selection biases, and adapt methods from causal inference. The basic one is **inverse propensity scoring**: weight each observation by one over the probability that it was observed, so rarely seen items count for more.

We estimated the average rating over all student and book pairs, which truly is 3.38, from the logged ratings alone. Propensities came from running the simulator's own logging rule many times.

| Estimator | Estimate |
| --- | --- |
| Average of the logged ratings | 3.83 |
| Inverse propensity scoring | 3.65 |
| Self-normalized inverse propensity scoring | 3.36 |
| Self-normalized, propensities floored at 0.05 | 3.63 |

The plain average overstates by 0.45. Self-normalizing, which divides by the sum of the weights, came within 0.03 of the truth. Flooring small propensities reduces variance and reintroduces bias. The method needs propensities for every observation, which a real system gets only if it records how it chose what to show, and a very small propensity makes the estimate noisy.

## Sampled Metrics

To save time, many studies rank each chosen item against only 100 random others instead of the whole catalog. Rendle showed that such sampled metrics are inconsistent with the exact ones and don't preserve statements like "A is better than B", not even in expectation. Our own run shows it.

| Model | Recall at 10, Full Ranking | Recall at 10, 100 Sampled Negatives |
| --- | --- | --- |
| Popularity | 0.120 | 0.352 |
| Item co-occurrence | 0.140 | 0.367 |
| Weighted ALS | 0.144 | 0.390 |
| BPR | 0.161 | 0.387 |

The full ranking puts BPR first. The sampled version puts weighted ALS first, and every number is two to three times higher. Rank the whole catalog when it is feasible, and state clearly when it isn't.

## The Feedback Loop

A recommender decides what people see, people respond, and the responses train the next model. Chaney, Stewart and Engelhardt showed with simulations that training on data confounded this way homogenizes user behavior without increasing utility.

We simulated 15 rounds. Each round the recommender showed five books to every student, some accepted, and it retrained. A share of slots was filled at random.

| Random Share of Slots | Distinct Books Shown, Last Round, of 500 | Share of Showings on the Top 10% of Books |
| --- | --- | --- |
| 0% | 40 | 100% |
| 10% | 365 | 91% |
| 30% | 491 | 74% |

With no random slots, the system showed 40 of 500 books, and every showing went to a top-decile book. The other 460 got no chance to be chosen, so the system could never learn that anyone wanted them. Even 10% random slots opened up most of the catalog.

## Doing It Better

- **Split by time**, so the test comes after the training, as in [Splitting Data Over Time](/data-ai/time-splits)
- **Compare against popularity** and report coverage and diversity beside accuracy
- **Log propensities** and keep some random exposure, which also gives unbiased data, as [Adaptive Experiments and Bandits](/data-ai/bandits) describes
- **Run live experiments** for the real question, as in [Controlled Experiments and A/B Tests](/data-ai/ab-testing)
- **Watch long-term measures**, such as whether users return and whether creators and sellers still get seen
- **Check effects by group**, as in [Evaluating Beyond Averages](/data-ai/slice-evaluation)

## Key Points

- Offline recall measures predicting what happened, which popularity and exposure shaped
- <u>In our simulation the popular list had good recall and was liked less than a random pick</u>
- Inverse propensity weighting corrects for what was shown, and needs logged propensities
- Sampled metrics can change which model looks best, so rank the full catalog when possible
- Without exploration a recommender narrows to a small part of the catalog, so keep some random exposure and measure coverage
