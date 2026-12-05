> **Collaborative filtering** recommends things using the behavior of many people and nothing about the things themselves. User-based methods find people with similar tastes and borrow their opinions. Item-based methods find things that the same people liked. Both are simple and strong, and both struggle with people and items that have little history.

The textbook app wants to suggest books a student might want: other editions, companion guides, books for the next course. The app knows little about what is inside a book. It does know who bought and rated what. This part of the book on specialized problems starts with the idea that this is often enough.

## The Data

Most of our experiments in these recommendation pages use simulated data: 1,200 students, 500 books and 27,514 ratings from 1 to 5. Each student rated about 23 books, so only 4.6% of all student and book pairs are filled.

Two things are built in because real data have them. Popular books are rated far more often: the top 10% of books receive 32% of all ratings. And students are more likely to rate books they like.

## Start With the Biases

Before any similarity, some students rate high and some books are loved. A **bias baseline** predicts the overall average plus how much this student tends to rate above or below it plus how much this book does. On held-out ratings, measured by root mean squared error:

| Method | Error |
| --- | --- |
| Always the overall average | 1.062 |
| Average plus student and book biases | 0.923 |

Any method that is not clearly better than the second row has learned nothing about taste. [Baselines and Heuristics](/data-ai/baselines) argued for this order.

## User-Based and Item-Based

The idea of collaborative filtering was put simply by the GroupLens system for netnews: predict scores from the heuristic that people who agreed in the past will probably agree again. Its two common forms:

- **User-based.** To predict a student's rating of a book, find students with similar ratings who rated that book, and average how far they were above or below their baseline, weighted by similarity
- **Item-based.** Find books rated similarly to this one among those the student has rated, and average the student's own ratings of them. Sarwar and colleagues at GroupLens studied this approach, and Amazon described an **item-to-item** version whose online computation scales independently of the number of customers and items, because the book-to-book similarities are computed in advance

Similarity is usually the correlation or cosine between two rows or columns, measured on the ratings both share, after removing biases. Two books rated by only two students can look perfectly similar by accident. A **shrinkage** term pulls similarities toward zero when few ratings support them.

| Method | Neighbors | Shrinkage | Error |
| --- | --- | --- | --- |
| Item-based | 10 | None | 0.914 |
| Item-based | 30 | None | 0.908 |
| Item-based | 30 | 50 | 0.885 |
| User-based | 30 | None | 0.895 |
| User-based | 30 | 50 | 0.866 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Rating error of recommenders compared with baselines">
<div class="hbar"><span>Overall average</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">1.062</span></div>
<div class="hbar"><span>Biases</span><span class="track"><span class="fill" style="--w: 87%"></span></span><span class="value">0.923</span></div>
<div class="hbar"><span>Item-based, shrunk</span><span class="track"><span class="fill" style="--w: 83%"></span></span><span class="value">0.885</span></div>
<div class="hbar peak"><span>User-based, shrunk</span><span class="track"><span class="fill" style="--w: 82%"></span></span><span class="value">0.866</span></div>
</div>
<figcaption>Error on held-out ratings. Shorter is better</figcaption>
</figure>

Shrinkage mattered more than the number of neighbors. In this data the user-based method did a little better than the item-based one. Published work often favors item-based methods at large scale, partly because item similarities change slowly and can be precomputed. Which wins depends on the ratio of users to items and on the data, so try both.

## The Cold Start

Neighbors need history. We split the test ratings by how many ratings the student had in training.

| Ratings the Student Had | Bias Baseline | Item-Based |
| --- | --- | --- |
| Under 10 | 0.867 | 0.926 |
| 10 to 19 | 0.933 | 0.889 |
| 20 to 39 | 0.952 | 0.900 |
| 40 or more | 0.880 | 0.809 |

For students with fewer than 10 ratings, the neighbor method was **worse** than the biases alone. With 40 or more, it was clearly better.

A new student, or a new book with no ratings, has no neighbors at all. This is the **cold start** problem. The usual answers are to fall back to popular and biased estimates, ask a few questions at sign-up, or use features of the book and student, as [Candidate Generation and Ranking](/data-ai/candidate-ranking) combines them.

## Strengths and Limits

| Strength | Limit |
| --- | --- |
| Needs no knowledge of the items | Needs interaction history |
| Explainable: "students who bought this also bought" | Popular items crowd out niche ones |
| Easy to build and update | Comparing every pair grows with the square of users or items |
| Finds surprising links | Data sparsity makes similarities noisy |

The next step is to learn a compact description of each student and book, which handles sparsity better, in [Matrix Factorization for Recommendations](/data-ai/matrix-factorization).

## Key Points

- Collaborative filtering uses behavior alone to find similar users or similar items
- Compare against a bias baseline, since most of the error reduction can come from it
- <u>Neighbor methods were worse than the baseline for students with fewer than 10 ratings and much better with 40 or more</u>
- Shrink similarities built on few shared ratings
- Cold start needs a fallback, such as popularity, features or asking
