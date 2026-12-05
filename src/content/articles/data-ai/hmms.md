> A **hidden Markov model** describes a system whose state you can't see, which changes over time and leaves noisy clues. The state moves with fixed probabilities that depend only on where it is now, and each observation depends only on the current state. Three algorithms answer what happened: forward filtering, smoothing and Viterbi, and a fourth learns the probabilities from observations alone.

[Bayesian Networks](/data-ai/bayes-nets) reasoned about a fixed set of variables. Many problems unfold in time: speech, motion, genes, demand. The state today depends on the state yesterday, and we observe it only through symptoms. A hidden Markov model is the simplest useful model of that.

## The Model

Suppose demand for textbooks is either **quiet** or **busy**, which no one records directly, and each day we see only the number of sales in three levels: low, medium and high. The model has three tables:

| Table | Values in Our Example |
| --- | --- |
| Start | Quiet with probability 2/3, busy with 1/3 |
| Transitions | Quiet stays quiet 90% of days, busy stays busy 80% |
| Observations | Quiet days are low, medium or high 60%, 30%, 10% of the time, busy days 10%, 35%, 55% |

The **Markov assumption** says tomorrow's state depends only on today's, not on the whole past. **Output independence** says today's sales depend only on today's state. Jurafsky and Martin name three problems for such a model: computing the likelihood of an observation sequence, decoding the most likely hidden states, and learning the probabilities.

## The Forward Algorithm

To know whether today is busy, given everything seen so far, update a belief one day at a time:

1. **Predict**: push yesterday's belief through the transition table
2. **Update**: multiply by how likely today's observation is in each state, and rescale to sum to 1

For the observation sequence low, medium, high, high, low, the probability of busy after each day was 0.08, 0.18, 0.61, 0.86, 0.28. Two high days in a row push it up, and a low day brings it back down, though not to where it started.

The method avoids enumerating state sequences. For 365 days with 2 states there are 2 to the power 365, about 10 to the power 110, possible hidden sequences. The forward algorithm takes on the order of N squared times T operations for N states and T days, here about 1,460.

## Filtering, Smoothing and Viterbi

- **Filtering** uses observations up to today. It suits real time decisions
- **Smoothing** uses the whole record to re-estimate each past day, combining a forward and a backward pass
- **Viterbi** finds the single most likely sequence of states, by keeping the best way to reach each state at each step and then following pointers back

We simulated 200 years of 365 days each and compared how often each method got the hidden state right.

| Method | Days Correct |
| --- | --- |
| Always say quiet | 66.2% |
| Use today's observation alone | 78.3% |
| Filtering | 82.4% |
| Viterbi | 83.7% |
| Smoothing | 85.4% |

Memory helps: filtering beats the single observation, and looking ahead as well as back helps more. Smoothing scored best because it picks the most probable state for each day, which is what the score counts. Viterbi optimizes the whole path, so it isn't built to maximize the daily score.

The shape of the path differs too. The true demand switched state 49 times a year on average. Using only each day's observation gave 113 switches, since every noisy day flips it. Smoothing gave 37 and Viterbi 21. Viterbi's path is the smoothest, and it misses short spells. Choose by what you need: the best per-day guess or the most plausible story.

## Learning Without Labels

The states are hidden, so the probabilities can't be counted directly. The **Baum-Welch** algorithm, an instance of expectation-maximization, guesses the probabilities, estimates the hidden states with forward and backward passes, re-estimates the probabilities from those estimates, and repeats. Each round never lowers the likelihood of the data.

It finds a local best, not always the best. We ran ten random starts on the same simulated data.

| Data | Likelihood Under the True Probabilities | Best and Worst of Ten Starts | What the Best Start Recovered |
| --- | --- | --- | --- |
| 365 days | −376.8 | −371.8 and −389.1 | Stays quiet 72%, busy 67%, with quiet days almost never high |
| 3,650 days | −3,800.5 | −3,798.0 and −3,896.5 | Stays quiet 90%, busy 76%, observations 59/31/10 and 8/37/55 |

With one year of data, the best fit scored higher than the truth: it had overfit, and its probabilities were wrong. With ten years it recovered close to the true values, 90% and 80% for staying and 60/30/10 and 10/35/55 for observations. The worst of the ten starts was about 100 units of log likelihood below the best, so several restarts are not optional.

## Limits and Descendants

An HMM assumes a few discrete states, a one-step memory and observations independent given the state. When the state is continuous with Gaussian noise, the same logic is the **Kalman filter**.

When it is high dimensional, **particle filtering** keeps a set of samples that move and are reweighted by the observations. For long-range patterns in text and speech, recurrent networks and then [Self-Attention](/data-ai/self-attention) replaced them, while [Modeling Sequences](/data-ai/modeling-sequences) shows how sequence models grew out of the idea.

## Key Points

- A hidden Markov model has a hidden state that changes by fixed probabilities and observations that depend on it
- The forward algorithm updates a belief in two steps, predict and update, avoiding an exponential enumeration
- <u>Smoothing gives the best day-by-day guess and Viterbi the most plausible single path, which was much smoother</u>
- Baum-Welch learns the probabilities from observations alone, and finds only a local best
- Use enough data and several random starts, since one year of data overfit in our test
