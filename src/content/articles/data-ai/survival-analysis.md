> **Survival analysis** studies how long it takes for something to happen, when for some cases it hasn't happened yet. Those unfinished cases are **censored**: we know only that the time is longer than what we observed. Dropping them, or pretending they finished, biases the answer badly. The Kaplan-Meier estimate and the Cox model use them correctly.

How long until a listed textbook sells? When we look, some have sold and many are still up. The ones still up are the interesting problem. Their time to sale isn't known, only that it is at least as long as they have been listed. The same shape appears for customer churn, equipment failure and time to recover from an illness.

## The Trap

We simulated 2,000 listings with a study that ends on day 90, so a listing is observed for at most 60 days. In all, 38% were still unsold when observation ended. The true median time to sale, known to the simulator, is 25.7 days. Three tempting answers:

| Method | Median Days to Sale |
| --- | --- |
| Only the listings that sold | 16.4 |
| Treat unsold ones as sold when observation ended | 17.9 |
| Kaplan-Meier, using the censored ones properly | 25.7 |
| The truth | 25.7 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Estimated median days to sale by method">
<div class="hbar"><span>Sold only</span><span class="track"><span class="fill" style="--w: 64%"></span></span><span class="value">16.4</span></div>
<div class="hbar"><span>Unsold counted as sold</span><span class="track"><span class="fill" style="--w: 70%"></span></span><span class="value">17.9</span></div>
<div class="hbar peak"><span>Kaplan-Meier</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">25.7</span></div>
</div>
<figcaption>Ignoring censoring made books look like they sell nine days sooner than they do</figcaption>
</figure>

Both shortcuts are about eight to nine days too optimistic. Keeping only sold listings selects the fast ones. Counting unsold ones as sold records a time that is too short.

## The Survival Curve

The **survival function** S(t) is the probability that the event has not happened by time t. The **Kaplan-Meier** estimate builds it step by step: at each time when something happens, multiply by the share of those still at risk who survived it. A censored case stays in the group at risk until it leaves, then simply drops out.

A small example with five listings observed at 3 (sold), 5 (still unsold, then censored), 6 (sold), 9 (sold) and 12 (censored):

| Day | Still at Risk | Sold That Day | S(t) |
| --- | --- | --- | --- |
| 3 | 5 | 1 | 4/5 = 0.80 |
| 6 | 3 | 1 | 0.80 × 2/3 = 0.53 |
| 9 | 2 | 1 | 0.53 × 1/2 = 0.27 |

The listing censored on day 5 counted in the first row and not later. In our full data, the estimate matched the truth at every point checked:

| Day | Kaplan-Meier Share Unsold | True Share | Using Only Sold Listings |
| --- | --- | --- | --- |
| 7 | 87.4% | 87.2% | 80.5% |
| 14 | 71.0% | 71.4% | 57.0% |
| 30 | 43.8% | 43.8% | 23.7% |

The accuracy depends on how many are still at risk. Repeating the study many times, the spread of the estimate at day 30 was 8.4 points with 50 listings, 4.2 with 200 and 1.2 with 2,000. The tail of a curve, where few remain, is the least reliable part.

## The Effect of Price

To ask how factors change the timing, use the **Cox proportional hazards** model, which Bradburn and colleagues describe as the most commonly used multivariate approach in medical survival data. The **hazard** is the rate of the event at time t among those who haven't had it yet. The model says each factor multiplies a baseline hazard by a constant, without assuming the baseline's shape.

We fitted it with the asking price relative to a fair price, and whether the book was in good condition. The simulator's true effects were −2.5 and +0.4.

| Factor | Estimated Coefficient | Hazard Ratio |
| --- | --- | --- |
| Price ratio, per 1.0 | −2.51 | 0.08 |
| Price ratio, per 0.1 higher | −0.25 | 0.78 |
| Good condition | +0.46 | 1.58 |

Asking 10% more than fair price lowers the daily chance of selling by about 22%, and good condition raises it by 58%. In days, for a book in good condition, the model's median time to sale is 14 days at 80% of the fair price, 21 days at the fair price and 31 days at 120%.

The key assumption is **proportional hazards**: the effect of a factor stays the same over time. If a low price helps only in the first week, the model is wrong, so check it. Other options model the time itself, as accelerated failure time models do.

## When Censoring Is Not Innocent

All of this assumes censoring is **unrelated** to when the event would have happened. A study ending on a fixed date is fine. Sellers taking down listings because they are not selling is not.

We removed slow listings more often than fast ones, about 28% of listings in total. Kaplan-Meier then estimated 19% still unsold at day 40, where the truth was 32%. Removing listings at random, with no link to their speed, left the estimate correct. No formula can detect this from the data alone, so ask why cases disappear.

Related traps: **competing risks**, where a different event, such as removal, prevents the one you study, and **immortal time**, where a group is defined by surviving long enough to join it.

## Key Points

- Censored cases are known only to be longer than observed, and they carry information
- <u>Dropping or mislabeling censored cases made our books look about eight to nine days faster to sell</u>
- Kaplan-Meier estimates the survival curve using everyone for as long as they are at risk
- The Cox model estimates how factors multiply the hazard, assuming the effect is constant over time
- Censoring related to the outcome biases every method, so find out why cases leave
