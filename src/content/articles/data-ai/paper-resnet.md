> In 2015 Kaiming He and colleagues at Microsoft Research showed that **residual learning**, in which a block of layers adds a correction to its input, lets networks of over a hundred layers train well. Their ensemble reached 3.57% top-5 error on ImageNet and won the 2015 classification contest.

The app's team has [How Batch Normalization Speeds Up Training](/data-ai/paper-batchnorm) in place and a simple plan: add layers, get a better model. It works for a while, then the deeper model comes out worse.

## The Puzzle

The paper opens with this. A 56-layer network had higher error than a 20-layer one, and higher **training** error too, so overfitting wasn't the explanation. Yet a good deeper solution exists on paper: copy the shallow network and let the extra layers pass their input through. Training did not find it.

The authors argued that vanishing gradients were unlikely to be the cause, since these networks used batch normalization and the backward signals looked healthy. The difficulty seemed to be with the optimization itself.

## The Change

Let a block learn only the difference from its input, and add the input back through a **shortcut** that has no parameters. Doing nothing then means pushing weights toward zero, which is easy.

<figure class="diagram">
<div class="flow">
<div class="node">Input x</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Two or three layers<br>learn F(x)</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Output F(x) + x</div>
</div>
<figcaption>The shortcut carries x around the layers to the addition</figcaption>
</figure>

## The Evidence

The test was clean: the same networks with and without shortcuts, the same number of parameters. Top-1 error on ImageNet validation:

| Layers | Plain | With Shortcuts |
| --- | --- | --- |
| 18 | 27.94% | 27.88% |
| 34 | 28.54% | 25.03% |

At 18 layers the shortcuts changed little. At 34 the plain network got worse than its shallow version and the residual one got clearly better. The smaller CIFAR-10 images allowed a wider sweep:

<figure class="chart">
<div class="hbars" role="img" aria-label="CIFAR-10 test error of residual networks by depth">
<div class="hbar"><span>20 layers</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">8.75%</span></div>
<div class="hbar"><span>32 layers</span><span class="track"><span class="fill" style="--w: 86%"></span></span><span class="value">7.51%</span></div>
<div class="hbar"><span>56 layers</span><span class="track"><span class="fill" style="--w: 80%"></span></span><span class="value">6.97%</span></div>
<div class="hbar peak"><span>110 layers</span><span class="track"><span class="fill" style="--w: 73%"></span></span><span class="value">6.43%</span></div>
<div class="hbar"><span>1,202 layers</span><span class="track"><span class="fill" style="--w: 91%"></span></span><span class="value">7.93%</span></div>
</div>
<figcaption>Error falls with depth up to 110 layers. The 1,202-layer network trained well and tested worse</figcaption>
</figure>

The 1,202-layer network reached under 0.1% training error, so it could be optimized. The authors suggested it overfitted, being far too large for that small dataset. Shortcuts removed one obstacle to depth and did not make depth free.

## The Follow Up

The same group then looked at what travels along the shortcut. Their 2016 analysis found that signals pass best when nothing at all sits on that path, and moved normalization and activation ahead of the weights. On CIFAR-10 a 1,001-layer network improved from 7.61% error with the original block to 4.92% with the new one.

## Why It Matters Beyond Images

The shortcut is now part of most deep architectures, including each sub layer of the transformer. [Residual Networks](/data-ai/residual-networks) has our own replication, where a plain 42-layer network learned nothing and its residual twin did well.

Images had a working recipe. Language needed something first: a way to turn words into numbers that carry meaning, which is where [How word2vec Learns Word Vectors](/data-ai/paper-word2vec) begins.

## Key Points

- Deeper plain networks could have higher training error, which is an optimization problem
- A residual block adds its input to a learned correction through a shortcut with no parameters
- <u>At 34 layers the shortcuts turned a loss from added depth into a clear gain, with the same parameter count</u>
- Very deep still needed enough data, as the 1,202-layer result shows
