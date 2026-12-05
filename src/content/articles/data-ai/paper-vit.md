> The **Vision Transformer**, from a Google team led by Alexey Dosovitskiy in 2020, cuts an image into patches and feeds them to a standard Transformer as if they were words. With enough pretraining data it matched or beat the convolutional networks of the day. With less, it did worse.

[How the Transformer Replaced Recurrence](/data-ai/paper-transformer) built a model for sequences of words. The app's cover photos are grids of pixels. [How AlexNet Won ImageNet](/data-ai/paper-alexnet) had made convolutions the standard for them. Did images need their own kind of network?

## Patches as Words

Attending between every pair of pixels is far too costly: a 224 by 224 image has about 50,000. So cut it into squares of 16 by 16 pixels, which gives 14 by 14, or 196 patches.

<figure class="diagram">
<div class="flow">
<div class="node">Cut into<br>patches</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Vector plus<br>position</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Transformer<br>encoder</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Class from<br>extra token</div>
</div>
<figcaption>Very little in this design knows that the input is a picture</figcaption>
</figure>

The authors deliberately changed as little as possible.

## What a Convolution Knows for Free

A convolution looks at neighbors first and applies the same filter everywhere. Those are built in assumptions, or **inductive biases**, and they are good ones for images. The Transformer has to learn from data which patches relate. Even the positions of patches start out meaning nothing to it.

## The Evidence

The paper pretrained on three datasets of growing size, then fine-tuned on ImageNet.

| Pretraining Set | Images | Outcome |
| --- | --- | --- |
| ImageNet | 1.3 million | Larger transformers did worse than smaller ones |
| ImageNet-21k | 14 million | Large and base performed about alike |
| JFT-300M, private to Google | 303 million | Larger models showed their full benefit |

On random subsets, a small Vision Transformer was far behind a ResNet of similar cost at 9 million images and ahead at 90 million and more. The largest model reached 88.55% accuracy on ImageNet, against 87.54% for the large convolutional baseline, and needed less computing to pretrain.

The paper's summary of this is that large scale training can win over built in assumptions.

## The Follow Up

Few teams have 300 million labeled images. Within months, Hugo Touvron and colleagues at Facebook trained vision transformers on ImageNet alone, on one computer in under three days, using heavy data augmentation and regularization. Their 86 million parameter model reached 83.1% top-1 accuracy with no outside data, and learning from a teacher network raised results further, up to 85.2%.

So the data requirement was partly a training recipe problem.

## What It Means for You

For a modest set of your own images, start from a pretrained network, convolutional or transformer, and compare on your data. [Vision Transformers](/data-ai/vision-transformers) shows what we saw at small scale.

Once images and words run through the same kind of network, the two can be trained to meet, which is [How CLIP Connects Images and Text](/data-ai/paper-clip).

## Key Points

- An image cut into patches can be processed by a standard Transformer
- It lacks the locality assumptions that convolutions have built in
- <u>It fell behind convolutions on smaller pretraining sets and overtook them on very large ones</u>
- Better training recipes later reduced how much data was needed
