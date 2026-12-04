> A trained model keeps traces of its training data, and attackers can read them. **Membership inference** tests whether a particular record was in the training set, usually because the model behaves more confidently on data it has seen. **Extraction** makes a model reproduce training text verbatim. Both are most dangerous for models that overfit or memorize rare data, and neither needs access to the training set itself.

Sellers entrust the app with names, phone numbers and addresses. A model trained on listings is a product of that data, and it is tempting to think the data stays behind once training ends. It doesn't completely. This page shows how much a model can reveal and which models reveal the most.

## What an Attacker Can Learn

| Attack | The Question | Example in the App |
| --- | --- | --- |
| Membership inference | Was this person's record in the training data? | Was this seller in the "scam review" training set, which would reveal they were once flagged? |
| Training data extraction | Can the model be made to output training examples? | Prompting a text model until it recites a seller's phone number |
| Attribute inference | Can a hidden attribute be inferred from the model's behavior? | Guessing a seller's campus from how the price model reacts to their listing |

The attacker needs far less than the training set. Shokri, Stronati, Song and Shmatikov studied the black-box case, where the attacker can only submit inputs and see outputs, and tested models trained by commercial machine learning services from Google and Amazon, finding that they can be vulnerable to membership inference attacks.

## Membership Inference by Confidence

The simplest attack uses the model's loss. A model is more confident and more often right on examples it was trained on than on new ones, so low loss on a record is evidence the record was a member.

We tested this on handwritten digit images, which we use as a stand-in for any records. For each model we compared the loss on training images with the loss on images it had never seen, and measured how well loss separates the two groups using AUC, where 0.5 is a coin flip and 1.0 is perfect. Each cell averages five runs.

| Model | Training Examples | Train Minus Test Accuracy | Attack AUC |
| --- | --- | --- | --- |
| Random forest, unlimited depth | 100 | 15.6 points | 0.933 |
| Random forest, unlimited depth | 600 | 3.9 points | 0.801 |
| Neural network, 256 units, little regularization | 100 | 10.6 points | 0.685 |
| Neural network, 256 units, little regularization | 600 | 3.0 points | 0.527 |
| Logistic regression, strong penalty | 100 | 12.4 points | 0.608 |
| Logistic regression, strong penalty | 600 | 2.1 points | 0.520 |

Three patterns appear.

**More data protects.** For every model, the attack got weaker with 600 examples than with 100, because no single example had as much influence.

**Overfitting is the leak.** The random forest memorized every training example, so its loss on members was almost zero, and even at 600 examples, with a 3.9-point accuracy gap, the attack scored 0.80. The regularized models leaked much less, and the neural network at 600 examples was close to a coin flip.

**Accuracy gap understates risk.** The random forest's gap at 600 examples was smaller than the logistic regression's at 100, yet its attack AUC was far higher. What matters is how differently the model treats members, not how much accuracy it loses on average.

An attack AUC near 0.5 is the goal. The aggregate hides individuals, since an attacker only needs to be right about a few records they care about. A stricter evaluation reports the rate of true detections at very low false alarm rates, which is harder than AUC.

## Extraction From Language Models

Language models are trained on text that may contain private data, and they can reproduce some of it. Carlini and colleagues attacked GPT-2 and extracted hundreds of verbatim text sequences from its training data, including personal information, chat logs, code and 128-bit UUIDs. They also found that larger models were more vulnerable than smaller models.

This follows from memorization: a bigger model has the capacity to store more specific strings, and a string repeated in the training set or unusual enough to be easily identifiable is the likeliest to be stored. For the app, if raw listings including phone numbers were in a text model's training data, a prompt that begins like a listing could bring a number back.

## What Reduces the Risk

| Defense | Effect | Cost |
| --- | --- | --- |
| Don't train on data you don't need | Nothing to leak | Less data |
| Remove or mask identifiers before training | Direct identifiers can't be recited | Masking misses indirect identifiers |
| Reduce duplicates in the training data | Repeated records are the most memorized | Needs effort |
| Regularize and stop training early | Less overfitting, so a smaller leak | Possible loss of accuracy |
| Return less detail from the model | Labels instead of probabilities give an attacker less to use | Less useful output |
| Add noise during training with a formal guarantee | A bound on what any one record can change, as in [Differential Privacy](/data-ai/differential-privacy) | Accuracy cost, especially on small data |
| Test your own model | Run the attack and look at what gets through | Effort, and an attack you didn't try may succeed |

A good habit is to treat the attack as a test in the release checklist: run a membership inference check on a held-out set and treat an AUC well above 0.5 as a finding to fix, as in [Evaluating Beyond Averages](/data-ai/slice-evaluation) for slices.

## Legal and Practical Notes

A model that can reproduce personal data may itself count as holding personal data, which touches privacy law, as in [Data Privacy and Compliance](/system-design/privacy). Deleting a person's row from a table doesn't remove its influence from a model trained earlier, and whether a deletion request requires retraining is a live question, so plan for how training data is tracked, as in [Metadata, Catalogs and Lineage](/data-ai/metadata-lineage).

## Key Points

- A model leaks traces of its training data, and an attacker only needs to query it
- Membership inference exploits the model being more confident on data it has seen
- <u>In our tests an unregularized forest leaked at 0.80 AUC even with a small accuracy gap, while a regularized network at 600 examples was near 0.5</u>
- Language models can recite training text, and larger models memorized more in the published study
- Reduce what is collected, regularize, cut duplicates, limit outputs, add formal noise, and test your own model
