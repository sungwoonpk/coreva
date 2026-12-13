# Simulations

Many articles quote numbers from small simulations we wrote ourselves. This folder holds the scripts that survive, so those numbers can be checked. It is not part of the built site.

## What is here and what is not

| Part | State |
|---|---|
| Data & AI, Phases 9 to 14 | 103 scripts: 94 run, 4 not checked because they are slow, 5 no longer run because a module was lost |
| Data & AI, Phases 1 to 8 | Original scripts lost. A number is reproducible only where a script was rewritten under `data-ai/` |
| System Design and Algorithms | Scripts lost, same as above |

These are working scripts kept as they were written: short names, little commentary. Scripts that read the site's own articles, such as the bag of words, tokenization and word vector ones, give slightly different numbers today, since the site has grown since they were run. "Runs" means the script finished without an error. It does not mean every number in an article was compared with its output.

## Run one

```sh
python3 -m venv .venv && source .venv/bin/activate
pip install -r sims/requirements.txt
pip install --no-deps dp-accounting==0.7.0   # only for phase-11/p2.py
cd sims/data-ai/phase-12 && python s1.py
```

Checked with Python 3.15. Run a script from inside its own folder.

## Rewritten during review

| Script | Article |
|---|---|
| [bandit.py](data-ai/phase-1/bandit.py) | [kinds-of-learning](../src/content/articles/data-ai/kinds-of-learning.md) |
| [array_speed.py](data-ai/phase-2/array_speed.py) | [tensors](../src/content/articles/data-ai/tensors.md) |
| [eda.py](data-ai/phase-3/eda.py) | [eda](../src/content/articles/data-ai/eda.md) |
| [peeking.py](data-ai/phase-3/peeking.py) | [experiment-pitfalls](../src/content/articles/data-ai/experiment-pitfalls.md) |
| [bandits.py](data-ai/phase-3/bandits.py) | [bandits](../src/content/articles/data-ai/bandits.md) |
| [hashing.py](data-ai/phase-5/hashing.py) | [crosses-hashing](../src/content/articles/data-ai/crosses-hashing.md) |
| [regularization.py](data-ai/phase-5/regularization.py) | [regularization](../src/content/articles/data-ai/regularization.md) |
| [fold_tests.py](data-ai/phase-5/fold_tests.py) | [comparing-models](../src/content/articles/data-ai/comparing-models.md) |

## Which script belongs to which article

Matched by a program, not by hand: the number in brackets is how many numbers the script prints that also appear in the article. Five or more is linked; two to four is marked "maybe". Timing results differ from machine to machine, so slow or timing scripts often show as not matched.

### Phase 9

| Script | Article | Runs |
|---|---|---|
| [a1.py](data-ai/phase-9/a1.py) | Not matched | No, needs a lost module |
| [a2.py](data-ai/phase-9/a2.py) | [rlhf](../src/content/articles/data-ai/rlhf.md) (13) | Yes |
| [a3.py](data-ai/phase-9/a3.py) | maybe decoding (4) | Yes |
| [a4.py](data-ai/phase-9/a4.py) | Not matched | No, needs a lost module |
| [corpus.py](data-ai/phase-9/corpus.py) | Shared helper | Yes |
| [h1.py](data-ai/phase-9/h1.py) | maybe decoding (4) | Yes |
| [m1.py](data-ai/phase-9/m1.py) | Not matched | No, needs a lost module |
| [m2.py](data-ai/phase-9/m2.py) | maybe rlhf (3) | Yes |
| [p1.py](data-ai/phase-9/p1.py) | Not matched | Yes |
| [t1.py](data-ai/phase-9/t1.py) | Not matched | Yes |
| [t2.py](data-ai/phase-9/t2.py) | maybe tokenization (4) | Yes |
| [t3.py](data-ai/phase-9/t3.py) | maybe rlhf (2) | Yes |
| [t4.py](data-ai/phase-9/t4.py) | [decoding](../src/content/articles/data-ai/decoding.md) (7) | Yes |
| [t5.py](data-ai/phase-9/t5.py) | [decoding](../src/content/articles/data-ai/decoding.md) (5) | Yes |
| [t6.py](data-ai/phase-9/t6.py) | Not matched | No, needs a lost module |
| [t7.py](data-ai/phase-9/t7.py) | Not matched | No, needs a lost module |
| [t8.py](data-ai/phase-9/t8.py) | maybe decoding (2) | Yes |

### Phase 10

| Script | Article | Runs |
|---|---|---|
| [lib10.py](data-ai/phase-10/lib10.py) | Shared helper | Yes |
| [s1.py](data-ai/phase-10/s1.py) | [ml-requirements](../src/content/articles/data-ai/ml-requirements.md) (6) | Yes |
| [s10.py](data-ai/phase-10/s10.py) | [hyperparameter-search](../src/content/articles/data-ai/hyperparameter-search.md) (12) | Yes |
| [s11.py](data-ai/phase-10/s11.py) | [tabular-model-choice](../src/content/articles/data-ai/tabular-model-choice.md) (7) | Yes |
| [s11b.py](data-ai/phase-10/s11b.py) | [tabular-model-choice](../src/content/articles/data-ai/tabular-model-choice.md) (6) | Yes |
| [s12.py](data-ai/phase-10/s12.py) | [error-analysis](../src/content/articles/data-ai/error-analysis.md) (13) | Yes |
| [s12b.py](data-ai/phase-10/s12b.py) | Not matched | Yes |
| [s13.py](data-ai/phase-10/s13.py) | [slice-evaluation](../src/content/articles/data-ai/slice-evaluation.md) (6) | Yes |
| [s13b.py](data-ai/phase-10/s13b.py) | [slice-evaluation](../src/content/articles/data-ai/slice-evaluation.md) (17) | Yes |
| [s14.py](data-ai/phase-10/s14.py) | Not matched | Yes |
| [s14b.py](data-ai/phase-10/s14b.py) | Not matched | Yes |
| [s15.py](data-ai/phase-10/s15.py) | [model-registry](../src/content/articles/data-ai/model-registry.md) (5) | Yes |
| [s16.py](data-ai/phase-10/s16.py) | maybe mlops-automation (2) | Yes |
| [s16b.py](data-ai/phase-10/s16b.py) | maybe mlops-automation (2) | Yes |
| [s17.py](data-ai/phase-10/s17.py) | Not matched | Not checked, runs over 4 minutes |
| [s17b.py](data-ai/phase-10/s17b.py) | Not matched | Not checked, runs over 4 minutes |
| [s18.py](data-ai/phase-10/s18.py) | [distribution-shift](../src/content/articles/data-ai/distribution-shift.md) (9) | Yes |
| [s18b.py](data-ai/phase-10/s18b.py) | [distribution-shift](../src/content/articles/data-ai/distribution-shift.md) (15) | Yes |
| [s19.py](data-ai/phase-10/s19.py) | [continual-learning](../src/content/articles/data-ai/continual-learning.md) (19) | Yes |
| [s19b.py](data-ai/phase-10/s19b.py) | [continual-learning](../src/content/articles/data-ai/continual-learning.md) (8) | Yes |
| [s2.py](data-ai/phase-10/s2.py) | [metric-alignment](../src/content/articles/data-ai/metric-alignment.md) (20) | Yes |
| [s20.py](data-ai/phase-10/s20.py) | [ml-technical-debt](../src/content/articles/data-ai/ml-technical-debt.md) (8) | Yes |
| [s20b.py](data-ai/phase-10/s20b.py) | Not matched | Yes |
| [s20c.py](data-ai/phase-10/s20c.py) | Not matched | Yes |
| [s3.py](data-ai/phase-10/s3.py) | Not matched | Yes |
| [s3b.py](data-ai/phase-10/s3b.py) | maybe weak-supervision (2) | Yes |
| [s4.py](data-ai/phase-10/s4.py) | [imperfect-predictions](../src/content/articles/data-ai/imperfect-predictions.md) (6) | Yes |
| [s5.py](data-ai/phase-10/s5.py) | Not matched | Yes |
| [s5b.py](data-ai/phase-10/s5b.py) | maybe labeling (2) | Yes |
| [s6.py](data-ai/phase-10/s6.py) | maybe ml-requirements (2) | Yes |
| [s6b.py](data-ai/phase-10/s6b.py) | maybe mlops-automation (2) | Yes |
| [s7.py](data-ai/phase-10/s7.py) | maybe augmentation-synthetic (2) | Yes |
| [s7b.py](data-ai/phase-10/s7b.py) | [augmentation-synthetic](../src/content/articles/data-ai/augmentation-synthetic.md) (6) | Yes |
| [s8.py](data-ai/phase-10/s8.py) | maybe time-splits (4) | Yes |
| [s8b.py](data-ai/phase-10/s8b.py) | [time-splits](../src/content/articles/data-ai/time-splits.md) (8) | Yes |
| [s9.py](data-ai/phase-10/s9.py) | Not matched | Yes |
| [t0.py](data-ai/phase-10/t0.py) | Not matched | Yes |

### Phase 11

| Script | Article | Runs |
|---|---|---|
| [a1.py](data-ai/phase-11/a1.py) | [adversarial-examples](../src/content/articles/data-ai/adversarial-examples.md) (5) | Yes |
| [a2.py](data-ai/phase-11/a2.py) | maybe adversarial-examples (4) | Yes |
| [a3.py](data-ai/phase-11/a3.py) | maybe human-oversight (4) | Yes |
| [f1.py](data-ai/phase-11/f1.py) | [fairness-tradeoffs](../src/content/articles/data-ai/fairness-tradeoffs.md) (7) | Yes |
| [f2.py](data-ai/phase-11/f2.py) | maybe local-explanations (4) | Yes |
| [g1.py](data-ai/phase-11/g1.py) | [ai-footprint](../src/content/articles/data-ai/ai-footprint.md) (9) | Yes |
| [i1.py](data-ai/phase-11/i1.py) | [interpretable-models](../src/content/articles/data-ai/interpretable-models.md) (7) | Yes |
| [i2.py](data-ai/phase-11/i2.py) | [global-explanations](../src/content/articles/data-ai/global-explanations.md) (10) | Yes |
| [i3.py](data-ai/phase-11/i3.py) | [local-explanations](../src/content/articles/data-ai/local-explanations.md) (16) | Yes |
| [i4.py](data-ai/phase-11/i4.py) | Not matched | Not checked, runs over 4 minutes |
| [i5.py](data-ai/phase-11/i5.py) | maybe explanation-limits (2) | Yes |
| [i6.py](data-ai/phase-11/i6.py) | Not matched | Yes |
| [i6b.py](data-ai/phase-11/i6b.py) | [explanation-limits](../src/content/articles/data-ai/explanation-limits.md) (5) | Yes |
| [p1.py](data-ai/phase-11/p1.py) | [privacy-attacks](../src/content/articles/data-ai/privacy-attacks.md) (9) | Yes |
| [p2.py](data-ai/phase-11/p2.py) | [differential-privacy](../src/content/articles/data-ai/differential-privacy.md) (11) | Yes |
| [p3.py](data-ai/phase-11/p3.py) | Not matched | Yes |
| [p3b.py](data-ai/phase-11/p3b.py) | Not matched | Yes |

### Phase 12

| Script | Article | Runs |
|---|---|---|
| [c4.py](data-ai/phase-12/c4.py) | Not matched | Yes |
| [s1.py](data-ai/phase-12/s1.py) | [agents-environments](../src/content/articles/data-ai/agents-environments.md) (16) | Yes |
| [s2.py](data-ai/phase-12/s2.py) | Not matched | Yes |
| [s3.py](data-ai/phase-12/s3.py) | maybe mcts (2) | Yes |
| [s4.py](data-ai/phase-12/s4.py) | [csp](../src/content/articles/data-ai/csp.md) (6) | Yes |
| [s5.py](data-ai/phase-12/s5.py) | [planning](../src/content/articles/data-ai/planning.md) (5) | Yes |
| [s6.py](data-ai/phase-12/s6.py) | [bayes-nets](../src/content/articles/data-ai/bayes-nets.md) (13) | Yes |
| [s7.py](data-ai/phase-12/s7.py) | [hmms](../src/content/articles/data-ai/hmms.md) (6) | Yes |
| [s8.py](data-ai/phase-12/s8.py) | [mcts](../src/content/articles/data-ai/mcts.md) (7) | Not checked, runs over 4 minutes |
| [s9.py](data-ai/phase-12/s9.py) | [mcts](../src/content/articles/data-ai/mcts.md) (5) | Yes |

### Phase 13

| Script | Article | Runs |
|---|---|---|
| [g1.py](data-ai/phase-13/g1.py) | Not matched | Yes |
| [g2.py](data-ai/phase-13/g2.py) | maybe survival-analysis (2) | Yes |
| [imp.py](data-ai/phase-13/imp.py) | Shared helper | Yes |
| [r1.py](data-ai/phase-13/r1.py) | [collaborative-filtering](../src/content/articles/data-ai/collaborative-filtering.md) (7) | Yes |
| [r10.py](data-ai/phase-13/r10.py) | Not matched | Yes |
| [r2.py](data-ai/phase-13/r2.py) | maybe ts-models (2) | Yes |
| [r3.py](data-ai/phase-13/r3.py) | [matrix-factorization](../src/content/articles/data-ai/matrix-factorization.md) (21) | Yes |
| [r4.py](data-ai/phase-13/r4.py) | [implicit-feedback](../src/content/articles/data-ai/implicit-feedback.md) (10) | Yes |
| [r5.py](data-ai/phase-13/r5.py) | Not matched | Yes |
| [r6.py](data-ai/phase-13/r6.py) | [candidate-ranking](../src/content/articles/data-ai/candidate-ranking.md) (19) | Yes |
| [r7.py](data-ai/phase-13/r7.py) | [candidate-ranking](../src/content/articles/data-ai/candidate-ranking.md) (5) | Yes |
| [r8.py](data-ai/phase-13/r8.py) | maybe candidate-ranking (3) | Yes |
| [r9.py](data-ai/phase-13/r9.py) | [recsys-evaluation](../src/content/articles/data-ai/recsys-evaluation.md) (5) | Yes |
| [sv.py](data-ai/phase-13/sv.py) | maybe survival-analysis (4) | Yes |
| [t1.py](data-ai/phase-13/t1.py) | [ts-basics](../src/content/articles/data-ai/ts-basics.md) (29) | Yes |
| [t2.py](data-ai/phase-13/t2.py) | [ts-models](../src/content/articles/data-ai/ts-models.md) (31) | Yes |
| [t3.py](data-ai/phase-13/t3.py) | [ts-evaluation](../src/content/articles/data-ai/ts-evaluation.md) (9) | Yes |
| [t4.py](data-ai/phase-13/t4.py) | [ts-decomposition](../src/content/articles/data-ai/ts-decomposition.md) (14) | Yes |
| [ts.py](data-ai/phase-13/ts.py) | Shared helper | Yes |
| [world.py](data-ai/phase-13/world.py) | Shared helper | Yes |

### Phase 14

| Script | Article | Runs |
|---|---|---|
| [perc.py](data-ai/phase-14/perc.py) | [paper-perceptron](../src/content/articles/data-ai/paper-perceptron.md) (7) | Yes |
| [sym.py](data-ai/phase-14/sym.py) | [paper-backprop](../src/content/articles/data-ai/paper-backprop.md) (5) | Yes |
