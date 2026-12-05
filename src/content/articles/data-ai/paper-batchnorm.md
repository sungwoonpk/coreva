> **Batch normalization**, introduced by Sergey Ioffe and Christian Szegedy of Google in 2015, rescales each layer's inputs using the mean and spread of the current batch of examples, then lets the network learn its own scale and shift. Training became much faster and less delicate. Why it works is a separate story from why its authors thought it would.

The app's image model is now deep, and training it is a nervous business. A learning rate a bit too high and the loss blows up. A starting scale a bit off and nothing moves. [How AlexNet Won ImageNet](/data-ai/paper-alexnet) took days of training, and every failed attempt cost days too.

## The Diagnosis

Each layer receives the output of the layers before it. As their weights change, the distribution of values it receives changes as well, so every layer is chasing a moving input. The paper named this **internal covariate shift** and set out to reduce it.

## The Method

For each unit, over the examples in a batch:

<figure class="diagram">
<div class="flow">
<div class="node">Compute batch mean<br>and variance</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Subtract mean<br>divide by spread</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Multiply and add<br>two learned numbers</div>
</div>
<figcaption>The two learned numbers let the layer recover any scale it needs</figcaption>
</figure>

The important detail is that this is part of the network, so gradients flow through the mean and variance. When the model is used later, fixed statistics gathered from training replace the batch ones, so one example's answer doesn't depend on its neighbors.

## The Evidence

The test bed was an Inception image classifier on ImageNet. The measure was how many training steps it took to reach the original network's best accuracy of 72.2%.

| Version | Steps to 72.2% | Best Accuracy |
| --- | --- | --- |
| Original Inception | 31.0 million | 72.2% |
| With batch normalization only | 13.3 million | 72.7% |
| Plus learning rate 5 times higher and related changes | 2.1 million | 73.0% |
| Plus learning rate 30 times higher | 2.7 million | 74.8% |

<figure class="chart">
<div class="hbars" role="img" aria-label="Training steps to reach 72.2 percent accuracy">
<div class="hbar"><span>Original</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">31.0M</span></div>
<div class="hbar"><span>Batch norm only</span><span class="track"><span class="fill" style="--w: 43%"></span></span><span class="value">13.3M</span></div>
<div class="hbar peak"><span>Rate 5 times higher</span><span class="track"><span class="fill" style="--w: 7%"></span></span><span class="value">2.1M</span></div>
<div class="hbar"><span>Rate 30 times higher</span><span class="track"><span class="fill" style="--w: 9%"></span></span><span class="value">2.7M</span></div>
</div>
<figcaption>The headline 14 times speedup combines normalization with a higher learning rate and other changes</figcaption>
</figure>

The original network with the higher rate diverged. With sigmoid units, which it could not train at all, the normalized one reached 69.8%. An ensemble of six reached 4.9% top-5 validation error. The authors also reported that dropout could often be reduced or removed.

## The Explanation, Questioned

In 2018 Shibani Santurkar and colleagues at MIT tested the diagnosis. They added random noise after the normalization layers, deliberately making the input distributions shift from step to step. Training still did about as well.

Their conclusion was that distributional stability has little to do with the success. What they found instead is that normalization makes the loss surface much smoother, so gradients stay predictive over longer steps and large learning rates become safe.

## What to Take Away

The method held up and the first explanation did not, or at least not as the main cause. That happens often in this field, so read a paper's measurements and its reasons separately.

It also has costs. The statistics are noisy for small batches, and training and use behave differently. [Batch and Layer Normalization](/data-ai/normalization-layers) measures both and shows the layer-wise alternative used in transformers. With training steadier, depth could be pushed further, until something else broke: [How ResNet Trains Very Deep Networks](/data-ai/paper-resnet).

## Key Points

- Batch normalization rescales layer inputs by batch statistics and then learns a scale and shift
- It allowed far higher learning rates and much faster training
- <u>With higher rates and related changes, the network reached the old best accuracy in 14 times fewer steps</u>
- The authors credited less internal covariate shift, and later experiments pointed to a smoother loss surface
