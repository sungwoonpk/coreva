> Most recommenders never see a rating. They see clicks, purchases and views, which say something was chosen but rarely that something was disliked. **Implicit feedback** methods handle this by treating absent interactions as weak, uncertain negatives. One approach weights each observation by confidence, and another learns to rank chosen items above the others.

[Matrix Factorization for Recommendations](/data-ai/matrix-factorization) minimized error on ratings. The textbook app mostly has something else: this student bought this book. There is no 2 star purchase. Everything not bought is a mix of "not interested" and "never saw it".

## What Makes It Different

- **Only positives are observed.** Training on positives alone would learn to say yes to everything
- **Absence is ambiguous.** A book not bought might be disliked, unknown or already owned
- **Strength varies.** Buying three times says more than viewing once
- **Exposure is biased.** People can only choose what they were shown

So the goal changes from predicting a number to ordering items: put what a student will choose near the top.

## Weighted Matrix Factorization

Hu, Koren and Volinsky treat the data as an indication of positive and negative preference with vastly varying confidence levels.

Every student and book pair gets a target, 1 if there was an interaction and 0 if not, and a **confidence** that is higher for interactions, often 1 + α times the strength. The model fits all pairs, including the zeros, with each weighted by its confidence, using alternating least squares with a shortcut that makes the zeros cheap.

## Learning to Rank

**Bayesian Personalized Ranking** (BPR), from Rendle and colleagues, optimizes ranking directly. It samples triples: a student, a book the student chose and one they did not, and adjusts the vectors so the chosen book scores higher.

The loss is the negative log of the logistic function of the score difference. Maximizing it relates closely to the area under the ROC curve, as [Thresholds, ROC and Precision-Recall Curves](/data-ai/roc-pr) describes: the probability that a random positive ranks above a random negative.

## A Test

We took the simulated interactions, held out 20% of each student's, and scored how well each method ranked the held-out books among those the student had not already chosen. We tuned settings on a separate validation split. **Recall at 20** is the share of held-out books found in the top 20, and **NDCG** also rewards finding them higher.

| Method | Recall at 20 | NDCG at 20 | AUC | Distinct Books Ever in a Top 20, of 500 |
| --- | --- | --- | --- | --- |
| Popularity | 0.201 | 0.125 | 0.742 | 46 |
| Item co-occurrence | 0.215 | 0.144 | 0.751 | 77 |
| Weighted ALS | 0.225 | 0.151 | 0.762 | 104 |
| BPR | 0.230 | 0.156 | 0.768 | 155 |

The learned methods beat popularity, by a modest margin, and spread recommendations over far more books: BPR put 155 different books in someone's top 20 and popularity only 46. A modest gain in recall can hide a large difference in what users see.

## Popularity Is Hard to Beat

The tuning mattered more than the method. Our first, untuned versions of weighted ALS and BPR lost to recommending the most popular books.

| Configuration | Recall at 20 |
| --- | --- |
| Popularity | 0.201 |
| Weighted ALS, little regularization, α = 10 | 0.159 |
| Weighted ALS, tuned | 0.225 |
| BPR, 30 passes with little regularization | 0.179 |
| BPR, 100 passes with little regularization | 0.169 |
| BPR, tuned | 0.230 |

More training passes made BPR worse, a sign of overfitting. A larger α in weighted ALS, which trusts interactions more, also hurt: with the same weak regularization, recall fell from 0.172 at α = 1 to 0.137 at α = 40. Report a tuned popularity baseline with every result.

## Negatives

BPR and many neural recommenders sample negatives, choosing a few unchosen items per positive. Sampling uniformly gives easy negatives. Sampling popular items gives harder ones and changes what the model learns. Some items that are sampled as negatives are ones the user would have liked, which limits how much the loss can be trusted.

## Other Losses

- **Pointwise** losses treat each pair as yes or no, like classification
- **Pairwise** losses, like BPR, compare two items
- **Listwise** losses consider the whole ranked list, and can target metrics like NDCG more directly
- **Softmax** over many items is common in neural retrieval, with sampled approximations

## Key Points

- Implicit data shows what was chosen, and absence is ambiguous
- Weighted factorization fits all pairs with confidence weights, and BPR learns to rank chosen above unchosen
- <u>Untuned factorization lost to popularity in our test, so tune on validation data and always include popularity</u>
- Similar recall can mean very different variety in what users are shown
- Which negatives you sample changes what the model learns
