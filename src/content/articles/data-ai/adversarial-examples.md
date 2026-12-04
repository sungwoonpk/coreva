> An **adversarial example** is an input altered slightly, often imperceptibly, to make a model give a wrong answer. The simplest attack takes one gradient step, and random noise of the same size does far less harm, because the damage comes from direction. Defenses that train on attacks help partly and cost accuracy.

A model that is 98% accurate on test data is accurate on data that behaves like the test data. Someone who wants it to fail doesn't send typical inputs. In the textbook app, a scammer wants a listing that the review model passes, and a competitor might try to push the price model. This page shows how easily a standard model is pushed, and what resists.

## The Surprise

Szegedy and colleagues reported that neural networks learn input-output mappings that are fairly discontinuous, and that a perturbation imperceptible to humans can cause misclassification. The same perturbation also fooled a network trained on a different subset of the data, so the flaw wasn't a quirk of one trained model.

Goodfellow, Shlens and Szegedy argued that the primary cause is the networks' linear nature. Consider a classifier that computes a weighted sum of d inputs. Change every input by a tiny amount ε in the direction that raises the sum, and the sum rises by ε times the total size of the weights, which grows with the number of inputs. Each input barely changes, and the output changes a lot.

## The Fast Gradient Sign Method

Their method is simple. Compute how the loss changes with each input, take the sign of that, and move every input by ε in that direction. It is one step.

We tested it on 8 by 8 handwritten digit images with pixel values from 0 to 1, using two models, a logistic regression and a neural network with one hidden layer of 64 units. Clean accuracy was 97.8% and 98.3%. We attacked each model, and also tried the logistic regression's adversarial images on the neural network, plus random noise of the same size as a comparison. Each cell is accuracy on 597 test images.

| ε, Maximum Change per Pixel | Logistic Regression, Attacked | Neural Network, Attacked | Neural Network, Fed the Logistic Regression's Images | Neural Network, Random Noise of Size ε |
| --- | --- | --- | --- | --- |
| 0.05 | 86.3% | 82.1% | 85.6% | 98.3% |
| 0.10 | 67.3% | 46.2% | 58.1% | 97.0% |
| 0.15 | 35.0% | 14.1% | 27.5% | 95.5% |
| 0.20 | 11.2% | 1.0% | 8.4% | 92.3% |
| 0.30 | 0.0% | 0.0% | 0.2% | 78.4% |

<figure class="chart">
<div class="hbars" role="img" aria-label="Neural network accuracy at epsilon 0.15 under three kinds of change">
<div class="hbar peak"><span>No change</span><span class="track"><span class="fill" style="--w: 98.3%"></span></span><span class="value">98.3%</span></div>
<div class="hbar"><span>Random noise, 0.15 per pixel</span><span class="track"><span class="fill" style="--w: 95.5%"></span></span><span class="value">95.5%</span></div>
<div class="hbar"><span>Crafted for another model</span><span class="track"><span class="fill" style="--w: 27.5%"></span></span><span class="value">27.5%</span></div>
<div class="hbar"><span>Crafted for this model</span><span class="track"><span class="fill" style="--w: 14.1%"></span></span><span class="value">14.1%</span></div>
</div>
<figcaption>The same size of change does little as noise and a great deal when aimed</figcaption>
</figure>

Three results matter.

**Direction beats size.** At ε = 0.15, a change of 15% of the pixel range, random noise lowered the network's accuracy by under 3 points and the aimed change by 84.

**Transfer.** Images crafted against the logistic regression, which the network never touched, still cut the network's accuracy to 27.5%. An attacker who can't see your model can build their own and rely on this, as Szegedy and colleagues found.

**Linearity at work.** The logistic regression's weights for one class sum in absolute value to 28.1. A change of 0.1 per pixel can therefore move that class's score by as much as 2.8, a large swing for a classifier whose scores usually differ by a few units.

## Training Against Attacks

Madry and colleagues framed defense as robust optimization, training the network to do well against the worst change inside a small ball around each input, which gave networks with significantly improved resistance to a wide range of attacks against a first-order adversary. A simple version is **adversarial training**: craft attacks against the current model, add them to the training data with their correct labels, and retrain.

We tried a crude version for ten rounds at ε = 0.15, accumulating attacked images across rounds.

| Model | Clean Accuracy | ε = 0.05 | ε = 0.10 | ε = 0.15 | ε = 0.20 |
| --- | --- | --- | --- | --- | --- |
| Neural network, ordinary | 98.3% | 82.1% | 46.2% | 14.1% | 1.0% |
| Neural network, adversarially trained | 98.7% | 91.3% | 66.8% | 34.2% | 15.2% |
| Logistic regression, adversarially trained | 95.0% | 84.6% | 62.8% | 36.3% | 11.9% |

The trained network gained 20 points at ε = 0.1 and kept its clean accuracy. The logistic regression, a linear model with no room to bend, gained nothing, and lost 2.8 points of clean accuracy. Three cautions:

- These numbers are against the same one-step attack the training used. A stronger iterative attack would lower them, so treat them as an upper bound
- A first attempt, three rounds of one-shot augmentation, left the network at 7% accuracy at ε = 0.1, worse than doing nothing. A likely cause is gradient masking, where the model makes the one-step attack's gradient uninformative without becoming robust. Always test a defense with a stronger attack than the one it trained on
- Robustness costs accuracy and compute, and it does not extend to attack types you didn't train on

## Where This Matters

| Setting | What an Attacker Changes |
| --- | --- |
| Image checks in the app | Pixels in a photo so the condition grader or a content filter misreads it |
| Spam and scam text | Words and spacing that keep the meaning for a human and dodge the classifier |
| Physical objects | Stickers on signs or objects, a class of attack on camera-based systems |
| Language models | Crafted text that overrides instructions, covered in [AI Safety and Red Teaming](/data-ai/alignment-safety) |

Perturbations on text are harder to make small, because words are discrete, but the idea carries over: find an input that is the same to a person and different to the model.

## Practical Steps

- Decide the threat model first: who the attacker is, what they can see, and what a change costs them
- Test with attacks, not only with random noise, and with strong ones, before and after any defense
- Add checks that don't rely on the model alone, such as limits on rates, account history and human review, as [Human Oversight and Automation Bias](/data-ai/human-oversight) discusses
- Keep monitoring live traffic for inputs unlike the training data, as in [Data Distribution Shifts](/data-ai/distribution-shift)

## Key Points

- A tiny, aimed change can flip a model's answer, and random noise of the same size usually doesn't
- Linear behavior in many dimensions explains much of it: a small shift per input adds up
- <u>In our test a change of 15% per pixel cut a neural network from 98.3% to 14.1% accuracy, while random noise of that size left it at 95.5%</u>
- Attacks transfer between models, so hiding your model doesn't protect it
- Adversarial training helped the network and not the linear model, and must be tested against stronger attacks than it trained on
