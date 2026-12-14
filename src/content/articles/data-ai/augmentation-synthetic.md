> **Data augmentation** makes new training examples by changing real ones in ways that shouldn't change the label, such as shifting an image by a pixel. **Synthetic data** is created from scratch by a simulator or by another model. Augmentation teaches a model what to ignore, and synthetic data can fill gaps, but a model trained on its own kind of output slowly loses the rare cases.

A model learns only from what the training set shows. If every training photo of a book cover is centered, the model has never been told that an off-center cover is still the same book. More data would fix that, but more data costs money. Augmentation and synthetic data are the cheaper ways to get it, and each comes with a risk.

## Augmentation: Teach What to Ignore

An augmentation encodes a belief: this change doesn't alter the answer. A cover moved two pixels to the left is still the same book, so the label stays. The idea is routine in image models, whose filters are described in [Convolutions and Feature Maps](/data-ai/convolutions).

We tried it on a small real dataset: 8 by 8 pixel images of handwritten digits that ship with scikit-learn. A small neural network trained on 100 images, then tested on about 1,300 images, once as they are and once with each test image moved by up to one pixel in each direction. The augmented version trained on each image plus four shifted copies. Both were averaged over eight random splits.

| Training Data | Accuracy on Test Images | Accuracy on Shifted Test Images |
| --- | --- | --- |
| 100 images | 89.3% | 36.2% |
| The same 100 plus four shifted copies each | 89.7% | 65.2% |

On the original test images the two models are about equal. On shifted images the plain one falls to 36%, since it learned exact pixel positions, and the augmented one holds 65%. The augmentation didn't make the model better at the test the team measured. It made it better at the case the team forgot to measure, which in real life is the one users supply.

## Choosing Augmentations

| Data | Common Changes | Danger |
| --- | --- | --- |
| Photos | Shifts, small rotations, crops, color jitter | Flipping text or digits, since 6 and 9 can swap |
| Audio | Added background noise, speed changes | Changes that alter the words |
| Text | Swapping words for synonyms, translating there and back | Changes that flip the meaning, such as dropping "not" |
| Tables | Adding small noise to numbers | Breaking rules between columns |

Each row has a way to break the rule that the label stays the same. A condition grade of "worn" may not survive a filter that brightens a photo until the stains vanish. Use only changes that a person would say leave the answer alone, and check a sample by eye.

Never augment the validation or test data in the same way, and augment after splitting. A shifted copy of a training image that ends up in the test set is a duplicate, which is the leakage of [Data Leakage](/data-ai/data-leakage).

## Synthetic Data

Synthetic data goes further and produces whole new examples:

- **From a simulator**, such as the driving or robot simulations behind [Markov Decision Processes](/data-ai/mdps), where the right answer is known because the simulator wrote it
- **From a model**, such as a language model asked to write example questions and answers, as in [Supervised Fine-Tuning and Instruction Tuning](/data-ai/sft)
- **From rules and templates**, such as filling in "Used [subject] textbook, [edition], good condition" with many combinations
- **From a fitted distribution**, to share data that follows the statistics of a private dataset

The strength is that labels come with the data and rare cases can be made on demand. The weakness is that a generator only knows what its designer or its training data knew. A simulator that leaves out a real effect will teach a model that effect doesn't exist. Test on real data, always.

## What Happens When Models Train on Models

If the generator was itself trained on data, the loop closes: models make text, the text enters the web, and the next models train on it. Research on this effect found that training on model-generated content causes irreversible defects, in which the tails of the original distribution disappear. It is called **model collapse**, and it has been shown in language models, in variational autoencoders and in Gaussian mixture models.

We reproduced the effect in its simplest form. Real data came from a distribution with heavy tails. Each generation fit a normal distribution to 100 samples and then drew the next generation's 100 samples from it. We ran 500 such chains for 100 generations:

| Generation | Median Spread of the Data | Median Largest Value Seen | Chains With Spread Under Half the Original |
| --- | --- | --- | --- |
| 0, real data | 1.35 | 5.1 | 0% |
| 1 | 1.35 | 3.7 | 0% |
| 10 | 1.25 | 3.6 | 0% |
| 50 | 0.86 | 2.9 | 16% |
| 100 | 0.52 | 2.1 | 49% |

The extremes vanish first. After a single generation the largest value dropped from 5.1 to 3.7, because a normal curve doesn't produce them. Then the spread wore down: every refit on a finite sample is a little off, and the errors accumulate in one direction, toward less variety. By generation 100 about half of the chains had lost over half their spread.

This is a toy with one fitted curve, not a language model, and the real effect depends on how much fresh real data stays in the mix. The lesson carries over: keep real data in every generation, and be wary of a training set filled with model output whose origin you can't trace, a point returned to in [Copyright, Licensing and Data Provenance](/data-ai/copyright-provenance).

## Key Points

- Augmentation changes real examples in ways that keep the label, and so teaches the model what to ignore
- In our test, shift augmentation left accuracy on normal images unchanged and raised accuracy on shifted images from 36% to 65%
- Each augmentation must be one a person would agree leaves the answer alone
- <u>Synthetic data is only as good as its generator, and the model must be tested on real data</u>
- Training models on their own output erases the rare cases first, so keep real data in the loop
