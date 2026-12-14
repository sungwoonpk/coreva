> Large recommenders work in two stages. **Candidate generation** quickly picks a few hundred plausible items from a catalog of millions. **Ranking** then spends more computation and richer information to order them. The first stage limits what the second can achieve, so it is judged by whether the good items are in the set, and the second by how well it orders them.

[Matrix Factorization for Recommendations](/data-ai/matrix-factorization) produced a score for every student and book. With 500 books that is cheap. With 5 million items and a page that must load in a fraction of a second, a detailed model can't look at all of them. This page splits the job in two.

## The Funnel

<figure class="diagram">
<div class="flow">
<div class="node">All items: millions</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Candidate generation: hundreds</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Ranking: order them</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Filters and rules: show a dozen</div>
</div>
<figcaption>Each stage sees fewer items and spends more on each</figcaption>
</figure>

YouTube's published recommendation design is an example: two neural networks, one for candidate generation and one for ranking, where the first retrieves a small subset of hundreds of videos from a large corpus.

## Why Not Rank Everything

We measured the time to score items for one user on a laptop, with 32-number vectors.

| Items | Dot-Product Retrieval | Small Neural Ranker on All Items | The Same Ranker on 200 Candidates |
| --- | --- | --- | --- |
| 10,000 | 0.1 ms | 4 ms | 0.06 ms |
| 1,000,000 | 14 ms | 1,171 ms | 0.06 ms |

Ranking a million items with even a small network took over a second, which a page can't wait. Retrieval by dot product is cheap, and the ranker on 200 candidates costs almost nothing, whatever the catalog size. Approximate nearest-neighbor indexes make retrieval cheaper still, as in [Vector Databases](/system-design/vector-databases).

## Candidate Sources

Systems usually combine several sources, each finding a different kind of good item:

- **Collaborative signals**, such as items similar to what the user used, from [Collaborative Filtering](/data-ai/collaborative-filtering)
- **Embedding retrieval**, the nearest item vectors to the user vector
- **Popularity and trending**, a good fallback for new users
- **Content**, such as the same course or author, which works for new items
- **Rules**, such as the next volume in a series

The measure for this stage is **recall**: the share of items the user later chose that are inside the candidate set. Ranking can't recover what was never retrieved. We compared our four sources on the simulated data, with each student's later choices held out.

| Candidates per Student | Popularity | Item Co-occurrence | Weighted ALS | BPR | Blend of Three |
| --- | --- | --- | --- | --- | --- |
| 20 | 0.201 | 0.215 | 0.225 | 0.230 | 0.219 |
| 50 | 0.359 | 0.375 | 0.401 | 0.394 | 0.383 |
| 100 | 0.542 | 0.553 | 0.574 | 0.585 | 0.570 |
| 200 | 0.762 | 0.770 | 0.792 | 0.798 | 0.784 |

Recall rises with the number of candidates: 54 to 59% of held-out books were among 100, and 76 to 80% among 200, out of 500 books. In this small simulation, the blend of popularity, co-occurrence and BPR did not beat the best single source. Blending helps when sources find different things, which has to be checked and not assumed.

## The Ranker

The ranker can use anything about the user, item and context: the scores from the sources, how recent the item is, its price, the time of day. It is trained to predict what the user will do, often a click or a purchase, with the ranking losses of [Implicit Feedback and Ranking Losses](/data-ai/implicit-feedback).

We trained a small logistic regression to combine the four scores, on a validation split.

| Setup | Recall at 20 |
| --- | --- |
| Best single source, BPR | 0.230 |
| Combined ranker scoring all 500 books | 0.234 |
| Same ranker on only 50 candidates | 0.233 |
| Same ranker on only 100 candidates | 0.236 |
| Same ranker on only 200 candidates | 0.235 |

The ranker gave a small gain over the best source, and restricting it to 50 candidates lost almost nothing, because its top picks were already among them. It put the most weight on the BPR score and a negative weight on popularity, correcting the source's tendency to push popular books.

## After Ranking

The final list is shaped by rules the model doesn't know: remove items already owned or out of stock, add variety so the page isn't ten editions of one title, respect legal and fairness limits, and leave room for exploration, as [Evaluating Recommenders and Feedback Loops](/data-ai/recsys-evaluation) explains why.

## Designing the Stages

| Question | Answer to Write Down |
| --- | --- |
| How many candidates? | Where recall stops rising enough to justify the cost |
| What latency for each stage? | A budget per stage, as in [Requirements for ML Systems](/data-ai/ml-requirements) |
| What features can the ranker compute in time? | Prefer precomputed ones, as in [Feature Stores and Training-Serving Skew](/data-ai/feature-stores) |
| What happens when a source is down? | A fallback list |

## Key Points

- Candidate generation reduces millions of items to hundreds, and ranking orders those
- The first stage is judged by recall, since the ranker can't recover what was never retrieved
- <u>Scoring a million items with a ranker took over a second, while scoring 200 candidates took a fraction of a millisecond</u>
- In our data a blend of sources did not beat the best one, so measure each source's contribution
- Business rules, variety and exploration act on the ranked list at the end
