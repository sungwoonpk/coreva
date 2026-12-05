> **Denoising diffusion probabilistic models**, by Jonathan Ho, Ajay Jain and Pieter Abbeel in 2020, add noise to an image a little at a time until almost no trace of it is left, then train a network to undo one step. Generating means starting from pure noise and denoising repeatedly. The paper showed this could produce samples as good as the leading methods.

[How GANs Train Two Networks Against Each Other](/data-ai/paper-gan) left the app with a fast generator that was hard to train. Is there a way to make images where the training target is simple and known?

## The Forward Process

Take a real image and blend in a small amount of Gaussian noise, 1,000 times over. This needs no learning. The amount per step rose from 0.0001 to 0.02, and from those numbers we computed how much of the original survives:

| Step | Weight on the Original Image | Weight on Noise |
| --- | --- | --- |
| 1 | 1.00 | 0.01 |
| 100 | 0.95 | 0.32 |
| 250 | 0.72 | 0.69 |
| 500 | 0.28 | 0.96 |
| 750 | 0.06 | 1.00 |
| 1,000 | 0.006 | 1.00 |

Halfway through, the picture is already mostly noise, and by the end the starting image has almost no trace. Any step can be produced from the original directly, with one draw of noise.

## The Training Task

<figure class="diagram">
<div class="flow">
<div class="node">Pick an image<br>and a step t</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Add known noise</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Network guesses<br>that noise</div>
</div>
<figcaption>The loss is the squared difference between the true noise and the guess</figcaption>
</figure>

The idea of reversing a noising process came from Jascha Sohl-Dickstein and colleagues in 2015. Ho and colleagues connected it to estimating which direction makes a noisy image more likely, and found that predicting the noise with a **simplified loss**, which drops the weighting the theory suggested, gave the best samples.

## The Evidence

On CIFAR-10 without class labels, the model reached an FID of 3.17, a distance between generated and real image statistics where lower is better. That was computed against the training set, as was usual. Against the test set it was 5.24.

The authors also said plainly that the models were not competitive on likelihood, the usual score for probability models, with the others of that family.

## The Cost and the Follow Up

Sampling ran the network once per step, so 1,000 passes for one image, where a GAN needs one. In 2021 Alex Nichol and Prafulla Dhariwal showed that learning the amount of noise in the reverse steps let sampling use about ten times fewer passes with little loss of quality, and that likelihoods could be made competitive.

[Diffusion Models](/data-ai/diffusion) runs the process on our own data and shows what the number of steps changes.

## Why It Caught On

Each training example poses an ordinary regression problem with a known answer. There is no opponent to balance. The price is paid at generation time, and much later work is about paying less.

These models make images. Reading them with the same machinery as text is the subject of [How Vision Transformers Read Images](/data-ai/paper-vit).

## Key Points

- A fixed process turns images into noise in small steps, and a network learns to reverse one step
- Training predicts the added noise with a plain squared error
- <u>Generation became a long series of small denoising steps, trading sampling time for stable training</u>
- The headline score was against the training set, and likelihood was a stated weakness
