> **Hyperparameter search** looks for good settings, such as a learning rate or tree size, by training many candidates and comparing them on held-out data. Grid search tries every combination on a lattice, random search samples settings, and early-stopping methods give weak candidates little time. **AutoML** automates this and more. The search is worth doing, but usually less than people hope.

[Hyperparameters and Cross-Validation](/data-ai/hyperparameters-cv) explained why settings are chosen on validation data and not on the training loss. This page is about the next question: with a limited budget of training runs, which settings do you try, and how long do you try them?

## The Search Space

A search needs ranges. Settings that act by factors of ten, such as a learning rate or a penalty, are searched on a log scale, so 0.001 and 0.01 get as much room as 0.1 and 1. Counts like the number of leaves are searched as whole numbers over a range. Our gradient boosted tree model had four settings:

| Setting | Range Searched |
| --- | --- |
| Learning rate | 0.003 to 0.5, log scale |
| Leaves per tree | 3 to 60 |
| Minimum listings per leaf | 5 to 120 |
| L2 penalty | 0.001 to 100, log scale |

We trained on 1,600 simulated listings and chose by average error on 1,200 validation listings from a later period. A third set of 1,200 listings, untouched by the search, gave the final score.

## Grid Search

Grid search picks a few values per setting and tries every combination. With three values for each of our four settings, that is 81 runs.

| Setting | Average Test Error Over the 81 Runs, at Each Value |
| --- | --- |
| Learning rate 0.01, 0.07, 0.4 | $6.67, $4.05, $4.11 |
| Leaves 4, 15, 50 | $5.04, $4.89, $4.91 |
| Minimum per leaf 10, 40, 100 | $4.93, $4.92, $4.97 |
| L2 penalty 0.01, 1, 50 | $4.86, $4.87, $5.09 |

One setting dominates. A learning rate of 0.01 was too slow to fit anything in 90 trees and cost over two dollars, while the other three settings moved the average by 5 to 23 cents. The same pattern shows up across data sets in published studies: for most, only a few of the hyperparameters really matter, and which ones differ from data set to data set. The conclusion drawn from that is that randomly chosen trials are more efficient than trials on a grid. The reason is visible in the table. A grid with three values per setting tests only three learning rates, however many runs are spent, because every combination repeats the same three. If the best rate lies between them, no run finds it.

## Random Search

Random search draws each setting independently from its range. Each of its runs tries a new learning rate, a new number of leaves and so on. With 27 runs it has tried 27 different learning rates, where a grid would have tried three. We repeated each random search 12 times:

| Method | Runs | Average Test Error of the Chosen Setting |
| --- | --- | --- |
| Grid | 81 | $3.99 |
| Random | 9 | $4.05 |
| Random | 27 | $4.02 |
| Random | 81 | $4.01 |

Nine random runs got within six cents of 81 grid runs. The gap is small here for two reasons we can see: the grid we chose happened to contain a good learning rate, 0.07, and this problem is forgiving, as the last section shows. Where a grid misses the good region, random search should win by more.

## Stopping Weak Runs Early

Most candidates are clearly bad after a short time. **Successive halving**, the core of the Hyperband method, gives many candidates a small budget, keeps the best third, gives the survivors three times more, and repeats. Its authors describe it as speeding up random search through adaptive resource allocation and early stopping, and report speedups of over an order of magnitude against Bayesian optimization on deep learning and kernel problems.

We tried it on 27 random settings, with the number of trees as the resource: all 27 got 10 trees, the best 9 got 30, the best 3 got 90.

| Method | Trees Trained in Total | Average Test Error |
| --- | --- | --- |
| Random search, 27 settings, 90 trees each | 2,430 | $4.02 |
| Successive halving, 27 settings | 810 | $4.08 |

Successive halving used a third of the work and lost six cents. It pays off most when training is slow, such as for a neural network, where a bad run can be seen early in its loss curve. It can make a mistake when a good setting starts slowly, which a very small learning rate does.

## Beyond Random

Other methods choose each next setting based on those already tried. Bayesian optimization fits a cheap model of how settings relate to scores and tries the most promising next, and works best when each run is costly and the space is small. **AutoML** systems go further and also search over preprocessing steps and model types. They save effort, but they don't change what is being optimized: a score on a validation set.

## Don't Overfit the Search

Each candidate is another look at the validation data. Pick the best of many and its validation score is optimistic, because the winner is partly lucky. Our best grid setting scored $3.91 on validation and $3.99 on the untouched test set, an optimism of 8 cents.

With hundreds of runs, or a small validation set, it grows. Keep a test set that the search never sees, and report that number, as [Training, Validation and Test Sets](/data-ai/train-val-test) says.

## Is It Worth It?

The median of the 81 grid settings had a test error of $4.11 and the best had $3.99, a gain of 3%.

The new edition flag in [Error Analysis](/data-ai/error-analysis) cut the error by 57%. Search polishes a model, and a missing input or a broken label is not something it can fix. A sensible order is to get the data and features right, find the one or two settings that matter by a small random search, then spend the remaining budget if the gain justifies the cost.

## Key Points

- Search settings on a log scale where they act by factors of ten
- Usually one or two hyperparameters matter, and a grid wastes runs repeating values of the ones that don't
- <u>Random search tries a new value of every setting on every run, so it explores the important ones more finely</u>
- Early stopping methods like successive halving cut the cost, and can discard slow starters
- The best of many candidates is optimistic on validation data, so keep a test set the search never touches
