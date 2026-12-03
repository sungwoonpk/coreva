> **Tabular data**, rows of listings with columns of different kinds, is the usual shape of business data. For it, gradient boosted trees have repeatedly matched or beaten neural networks on medium-sized datasets, while using less tuning. The reasons are about how the models treat irregular patterns, useless columns and the meaning of each column, and they tell you when a neural network is still the better choice.

Deep learning won images, speech and text, and it is tempting to assume it wins everywhere. Most of the textbook app's data doesn't look like a photo or a sentence. It is a table: price, age, condition, subject, a flag. This page asks which model family to try first on such data, and why.

## What Published Comparisons Found

Grinsztajn, Oyallon and Varoquaux benchmarked neural networks and tree-based models such as XGBoost and random forests on a standard set of 45 datasets. They found that tree-based models remain state of the art on medium-sized data, about 10,000 samples, even without accounting for their speed.

Shwartz-Ziv and Armon compared recent deep models for tabular data with XGBoost and found that XGBoost outperformed them across the datasets, including those used in the papers that proposed the deep models, and needed much less tuning. They also found that an ensemble of deep models and XGBoost did better than XGBoost alone.

The first paper also names three properties a tabular neural network should have: robustness to uninformative features, preserving the orientation of the data, and learning irregular functions easily. We tested each on a controlled problem.

## Three Tests

We built a problem with six informative features and 3,000 training and 3,000 test rows, and compared gradient boosted trees with a neural network of two layers of 64 units. Scores are R squared on the test rows, where 1 is perfect, averaged over four runs. The setup is ours, not the paper's.

**Test 1: smooth versus irregular patterns.** In one version the target is a smooth curve of the features. In the other it is a sum of jumps, such as "above this price" and "newer than this", which real tables are full of.

| Target | Trees | Neural Network |
| --- | --- | --- |
| Smooth | 0.958 | 0.968 |
| Irregular, with jumps | 0.963 | 0.840 |

On the smooth target the network wins slightly. On jumps it trails by 0.12, since a network of smooth units must bend itself into steps while a tree splits exactly where the jump is.

**Test 2: useless columns.** We added 20 columns of pure noise.

| Target | Model | No Noise Columns | 20 Noise Columns |
| --- | --- | --- | --- |
| Irregular | Trees | 0.963 | 0.963 |
| Irregular | Neural network | 0.840 | 0.654 |
| Smooth | Trees | 0.958 | 0.950 |
| Smooth | Neural network | 0.968 | 0.922 |

Trees barely noticed the noise, because a split on a useless column rarely wins. The network has to learn weights of zero for each of 20 columns from limited data, and loses 0.19 on the irregular target.

**Test 3: rotating the columns.** We mixed the columns by a random rotation, so each new column combines all the old ones. A network treats all inputs symmetrically and shouldn't mind. A tree splits on one column at a time and does.

| Target | Model | Original Columns | Rotated |
| --- | --- | --- | --- |
| Irregular | Trees | 0.963 | 0.750 |
| Irregular | Neural network | 0.840 | 0.858 |
| Smooth | Trees | 0.958 | 0.936 |
| Smooth | Neural network | 0.968 | 0.968 |

Once the columns are mixed, the jumps no longer line up with any one column, and the trees drop by 0.21 on the irregular target. The network doesn't change.

The lesson is that a tree's advantage depends on each column meaning something on its own, which is true of "age" and "condition" in a table, and false of the pixels of an image. When every column is a blend, as with embeddings, the advantage shrinks. Combining the tests, on a smooth target with rotation and 20 noise columns, the network won by 0.93 to 0.69.

## On Our Own Data

On the price data from the earlier pages, with 4,800 training listings, the models came out close. Adding columns of pure noise changed that:

| Noise Columns Added | Ridge Regression | Gradient Boosted Trees | Neural Network |
| --- | --- | --- | --- |
| 0 | $3.22 | $3.30 | $3.26 |
| 20 | $3.22 | $3.30 | $3.96 |
| 60 | $3.23 | $3.32 | $5.06 |

Ridge regression is again as good as anything, because this simulated price is nearly linear in the logs of its inputs, and real data is rarely so tidy. The neural network, which matched the others without noise, lost $1.80 with 60 useless columns. A table with hundreds of columns, many of them irrelevant, is the normal case in practice. [Selecting Features](/data-ai/feature-selection) can help a network, and trees mostly manage without it.

## Other Practical Differences

| Concern | Trees | Neural Networks |
| --- | --- | --- |
| Missing values | Many libraries handle them directly | Need filling in or a missing flag, as in [Missing Data](/data-ai/missing-data) |
| Scaling of columns | Not needed | Needed |
| Settings to tune | Fewer | More, and results vary by seed |
| Training and prediction speed | Fast on a laptop | Slower, faster with specialized hardware |
| Mixing in text, images or very large data | Awkward | A natural fit, as in [Multimodal Models](/data-ai/multimodal) |
| Learned reusable representations | No | Yes, as in [Transfer Learning with Pretrained Networks](/data-ai/transfer-learning) |

## A Sensible Order

1. A linear model, as the baseline from [Baselines and Heuristics](/data-ai/baselines)
2. Gradient boosted trees, with a small search from [Hyperparameter Search and AutoML](/data-ai/hyperparameter-search)
3. A neural network only if there is a reason: very large data, text or images in the table, or the need to share one learned representation across tasks
4. An ensemble of the best of each, if the extra accuracy is worth the extra system

The evidence is for medium-sized data. With millions of rows, or inputs that aren't tabular at heart, the results can change, so measure on your own data.

## Key Points

- On medium-sized tables, gradient boosted trees match or beat neural networks, with less tuning
- Trees handle irregular jumps and useless columns well, and networks handle smooth patterns and mixed columns
- <u>In our test, adding 60 useless columns cost the neural network $1.80 and the trees about 2 cents</u>
- Start with a linear model and boosted trees, and move to a network when the data or inputs call for it
- Measure on your own data, because the advantage depends on size and structure
