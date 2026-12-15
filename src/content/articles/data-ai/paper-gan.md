> In 2014 Ian Goodfellow and colleagues at the Université de Montréal proposed **generative adversarial networks**: a generator that turns random noise into samples and a discriminator that tries to tell them from real data, trained against each other. The generator improves by learning what fools its opponent.

The app's designers want sample book cover pictures for testing, new ones, not copies. A network trained to output the average of all covers produces mud. The hard part of generation is saying what "looks real" means.

## The Idea

Rather than write that measure down, **learn** it. The paper's picture is a forger and the police: each gets better because the other does.

<figure class="diagram">
<div class="flow">
<div class="node">Random noise</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Generator<br>makes a sample</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Discriminator<br>real or made?</div>
</div>
<figcaption>The discriminator also sees real examples. Its judgment, passed backward, is how the generator learns</figcaption>
</figure>

Training alternates: some steps for the discriminator, then one for the generator, both by backpropagation. No probability of the data is ever written out.

## What Was Proved

For a fixed generator, the best possible discriminator says an item is real with probability data ÷ (data + generator). Take three kinds of cover, with made up shares:

| Kind | Share in Real Data | Share From Generator | Best Discriminator Says Real |
| --- | --- | --- | --- |
| Plain | 0.50 | 0.20 | 0.71 |
| Diagram | 0.30 | 0.30 | 0.50 |
| Photo | 0.20 | 0.50 | 0.29 |

The generator is pushed toward kinds scored above one half. The paper showed that the game has one best outcome: the generator matches the data and the discriminator answers one half everywhere. The proof assumes any function is available and the discriminator is trained to its best. Real networks give neither.

## A Practical Fix in the Paper

Early on, fakes are obvious. Suppose the discriminator gives a fake only 0.01 probability of being real. The strength of the signal on the generator depends on which goal it uses, measured on the raw score before it is squashed into a probability:

| Generator Goal | Size of the Slope on the Discriminator's Raw Score |
| --- | --- |
| Make "this is fake" less likely, as in the game | 0.01 |
| Make "this is real" more likely | 0.99 |

So the authors suggested the second goal, which keeps the same resting point and learns far faster at the start.

## What Was Hard

The paper named the main drawback: the two must be kept in step. If the generator runs ahead, it can map many different noise inputs to the same output, now called **mode collapse**, which the authors nicknamed the Helvetica scenario. Measuring quality was also weak; the paper used a rough likelihood estimate and said so.

Many variants followed with new losses. In 2017 Mario Lucic and colleagues at Google compared them with equal tuning budgets and found that most reached similar scores given enough searching, with no tested method consistently beating the version with the second goal above.

## Where It Stands

[Generative Adversarial Networks](/data-ai/gans) shows training behavior with our own run, and [Evaluating Generative Models](/data-ai/evaluating-generative) takes up measurement. GANs make a sample in one pass, which is fast. Their training is touchy, and a gentler approach took over much of image generation: [How Diffusion Models Generate Images](/data-ai/paper-ddpm).

## Key Points

- A generator and a discriminator are trained against each other
- With ideal networks and training, the only resting point has the generator matching the data
- <u>A learned judge replaces a hand written measure of what looks real</u>
- Keeping the two in step is hard, and the generator can collapse onto a few outputs
