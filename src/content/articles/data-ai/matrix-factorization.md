> **Matrix factorization** gives every user and every item a short list of numbers, called factors, and predicts a rating from how well the two lists match. It fills a mostly empty table by finding a low-dimensional structure behind it. It usually beats neighbor methods, and its main knobs are the number of factors and the strength of regularization.

[Collaborative Filtering](/data-ai/collaborative-filtering) compared students and books directly, and struggled when two had little in common. Matrix factorization compares them through hidden qualities. A student might lean toward theory, and a book might be theoretical. Neither is recorded, but both can be learned from the pattern of ratings.

## The Model

Arrange ratings in a table with students as rows and books as columns. Most cells are empty. Choose a number of factors k. Each student u gets a vector p of k numbers, each book i gets a vector q, and the prediction is

rating ≈ average + student bias + book bias + p · q

where p · q is the sum of products of matching entries. It is large when the student's and the book's strong factors line up. The model learns all vectors by minimizing the squared error on the ratings that exist, plus a **regularization** penalty on the size of the vectors, so that students with few ratings don't get extreme ones.

Koren, Bell and Volinsky wrote that the Netflix Prize competition demonstrated matrix factorization models to be superior to classic nearest-neighbor techniques, and that they can also use implicit feedback, temporal effects and confidence levels.

## Training

Two common ways:

- **Stochastic gradient descent** visits one rating at a time and nudges the vectors, as in [Stochastic and Minibatch Gradient Descent](/data-ai/sgd)
- **Alternating least squares** (ALS) fixes the book vectors and solves for each student exactly, then fixes students and solves for books, and repeats. Each half is an ordinary regularized regression, and the rows can be solved in parallel

This looks like [Singular Value Decomposition](/data-ai/svd), but plain SVD needs a complete table. Factorization fits only the observed cells.

## How Many Factors

We trained ALS on the same simulated ratings as the previous page. The data were generated with four taste dimensions.

| Factors | Error on Training Ratings | Error on Held-Out Ratings |
| --- | --- | --- |
| 1 | 0.794 | 0.896 |
| 2 | 0.740 | 0.877 |
| 4 | 0.661 | 0.843 |
| 8 | 0.586 | 0.853 |
| 16 | 0.523 | 0.866 |
| 32 | 0.484 | 0.868 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Held-out error by number of factors">
<div class="hbar"><span>1 factor</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">0.896</span></div>
<div class="hbar"><span>2 factors</span><span class="track"><span class="fill" style="--w: 97.9%"></span></span><span class="value">0.877</span></div>
<div class="hbar peak"><span>4 factors</span><span class="track"><span class="fill" style="--w: 94.1%"></span></span><span class="value">0.843</span></div>
<div class="hbar"><span>8 factors</span><span class="track"><span class="fill" style="--w: 95.2%"></span></span><span class="value">0.853</span></div>
<div class="hbar"><span>32 factors</span><span class="track"><span class="fill" style="--w: 96.9%"></span></span><span class="value">0.868</span></div>
</div>
<figcaption>The lowest held-out error was at four factors, the number used to generate the data</figcaption>
</figure>

Training error falls steadily as factors are added. Held-out error is lowest at four, where the model matches the structure, then rises as extra factors fit noise. This is the usual picture of [Overfitting and Underfitting](/data-ai/overfitting). Against the previous page: biases alone gave 0.923, the best neighbor method 0.866, factorization 0.843. If the data held the truth exactly, an oracle would still have 0.598, the noise in the ratings themselves.

## Regularization

With eight factors, we varied the penalty λ.

| λ | Training Error | Held-Out Error |
| --- | --- | --- |
| 0.1 | 0.381 | 1.179 |
| 1 | 0.396 | 0.920 |
| 3 | 0.493 | 0.850 |
| 5 | 0.586 | 0.853 |
| 10 | 0.748 | 0.879 |
| 30 | 0.858 | 0.923 |

Too little penalty and the model memorizes, scoring 0.381 on training and 1.179 on held-out data, worse than predicting biases. Too much and the vectors shrink toward zero, leaving only the biases, 0.923. The best value was near 3 to 5. Choose it on validation data, not on training error.

## Reading the Factors

The learned factors are not labeled "theory" or "practical", and they can be rotated without changing any prediction. We measured how well the learned student and book match tracks the true taste match in the simulation: a correlation of 0.54, which is useful and far from perfect with 23 ratings per student. Interpret factors with care, and check what books score high on one before naming it.

## Beyond Ratings

- **Implicit data** such as clicks and purchases need a different loss, covered in [Implicit Feedback and Ranking Losses](/data-ai/implicit-feedback)
- **Features** can be added to the vectors, which helps with cold start
- **Time** matters: tastes drift, and factors can vary with time
- **Scale**: factors turn recommendation into finding nearby vectors, which is fast with the indexes of [Vector Databases](/system-design/vector-databases)

## Key Points

- Each user and item gets a vector, and the rating is their dot product plus biases
- Alternating least squares or gradient descent fit only the observed ratings
- <u>Held-out error was lowest at the true number of factors, four, while training error kept falling</u>
- Regularization is essential: with almost none the model did worse than guessing biases
- Learned factors are not automatically meaningful, so check before naming them
