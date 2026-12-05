> **AlexNet**, by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, is the deep convolutional network that won the ImageNet recognition contest in 2012 by a wide margin. It combined a large labeled dataset, graphics processors and a few training choices. Its paper is the usual marker for the start of deep learning's rise.

A student photographs a book and the app should recognize what is in the picture. Through the 2000s the common route was to design image features by hand and train a simple classifier on top. [How Backpropagation Trains Networks](/data-ai/paper-backprop) had promised features learned from data. On large natural images that promise still had to be shown.

## The Setting

The contest subset of ImageNet had about 1.2 million training images in 1,000 classes. The score was usually the **top-5 error**: the share of images where the right label is not among the model's five best guesses.

<figure class="chart">
<div class="hbars" role="img" aria-label="Top-5 error in the 2012 contest">
<div class="hbar"><span>Second best entry</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">26.2%</span></div>
<div class="hbar"><span>AlexNet, one network</span><span class="track"><span class="fill" style="--w: 69%"></span></span><span class="value">18.2%</span></div>
<div class="hbar"><span>Five networks averaged</span><span class="track"><span class="fill" style="--w: 63%"></span></span><span class="value">16.4%</span></div>
<div class="hbar peak"><span>Winning entry, seven networks</span><span class="track"><span class="fill" style="--w: 58%"></span></span><span class="value">15.3%</span></div>
</div>
<figcaption>The famous 15.3% is an average of seven networks, two of them pretrained on a larger release of ImageNet</figcaption>
</figure>

Even one network was far ahead of the second entry, which combined classifiers built on designed features.

## The Network

Five **convolutional** layers, which slide small filters across the image, were followed by three **fully connected** layers. [CNN Architectures](/data-ai/cnn-architectures) shows the family. We counted the weights from the layer sizes in the paper:

| Layers | Parameters | Share |
| --- | --- | --- |
| Five convolutional | 2.3 million | 4% |
| Three fully connected | 58.6 million | 96% |
| Total | 61.0 million | 100% |

Nearly all the weights sit at the end, while the convolutions that do the seeing are small. Later designs cut the fully connected part sharply.

## What Made It Trainable

- **ReLU**, the function that passes positive values and zeroes the rest, reached a set training error six times faster than tanh in a CIFAR-10 test
- **Two graphics processors** with 3 GB each split the network, and training took five to six days
- **Data augmentation** used random crops and mirror images, and shifted colors
- **Dropout** randomly silenced units in the first two fully connected layers, roughly doubling the iterations needed

With 60 million parameters, overfitting was the main danger, and the last two items were the defense. [Dropout, Weight Decay and Early Stopping](/data-ai/dl-regularization) covers the second.

## What It Changed

The organizers of the contest later called 2012 a turning point for large scale object recognition. In 2013 the vast majority of entries used deep convolutional networks.

None of the main ingredients was new alone. Convolutional networks and backpropagation were decades older. What the paper showed is what happened when they met enough data and computing power, and that depth mattered: removing a convolutional layer made results worse.

## Reading It Today

Some choices didn't last. A form of response normalization used in the paper gave way to the methods in [Batch and Layer Normalization](/data-ai/normalization-layers), and large first filters gave way to stacks of small ones. The habit it established did last: take a network trained on a big dataset and reuse it, as in [Transfer Learning with Pretrained Networks](/data-ai/transfer-learning).

Going deeper was the obvious next step, and it made training touchy. [How Batch Normalization Speeds Up Training](/data-ai/paper-batchnorm) is about that.

## Key Points

- A deep convolutional network trained on 1.2 million images beat designed features by a wide margin in 2012
- ReLU, graphics processors, augmentation and dropout made it trainable
- <u>The winning 15.3% was an ensemble, and a single network scored 18.2% against the runner up's 26.2%</u>
- Most of its 61 million parameters were in the fully connected layers
- Its lasting lesson was that data and computing power let learned features win
