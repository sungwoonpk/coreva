> **CLIP**, from Alec Radford and colleagues at OpenAI in 2021, trains an image encoder and a text encoder together on 400 million pictures with their captions from the web, so that matching pairs land close together. A new classifier can then be made by writing the class names, with no training images.

The app's photo sorter knows "textbook" and "notebook". Tomorrow the team wants "lab coat". With an ordinary classifier that means collecting labeled photos and training again. [How Vision Transformers Read Images](/data-ai/paper-vit) still ended with a fixed list of classes.

## The Idea

The web is full of images with text beside them. Instead of predicting a class number, learn which caption goes with which image.

<figure class="diagram">
<div class="flow">
<div class="node">Batch of<br>pairs</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Encode<br>both sides</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Compare<br>all with all</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Raise the<br>true pairs</div>
</div>
<figcaption>Each pair's mismatches come free from the others in the batch</figcaption>
</figure>

With a batch of 32,768, each image has one right caption and 32,767 wrong ones. By our arithmetic, a model guessing blindly would score a loss of about 10.4, the logarithm of the batch size.

## Zero Shot Classification

To classify among new labels, turn each into a sentence such as "a photo of a lab coat", encode the sentences, and pick the one closest to the image. This is called **zero shot**: no training examples of the task.

On ImageNet it reached 76.2%, matching the original ResNet-50, which had been trained on 1.28 million labeled images for exactly that task. An earlier attempt at zero shot ImageNet had reached 11.5%. A Google model published the same year, trained with the same kind of loss on over a billion noisy pairs, reached 76.4%.

## Where It Failed

The authors listed the weaknesses at length:

- Poor on fine distinctions, such as car models or flower species
- Struggled to count objects
- Only 88% on handwritten digits, where logistic regression on raw pixels does better, because such images were nearly absent from training
- It can choose only among the labels you write
- It learned social biases from uncurated web data

They also cautioned that they had repeatedly checked validation sets during development, which a truly zero shot use could not.

## Why It Held Up Under Shift

CLIP kept its accuracy on altered versions of ImageNet far better than earlier models. Was it the language? In 2022 Alex Fang and colleagues separated the possible causes and found that the more varied training data was the main one, with language supervision and the loss contributing little.

## Where It Goes

[Multimodal Models](/data-ai/multimodal) shows how such paired encoders feed language models, and [Self-Supervised and Contrastive Learning](/data-ai/self-supervised) covers the loss family. Learning from raw text without labels had already reshaped language processing, which is the next group of papers, beginning with [How BERT Pretrains on Both Directions](/data-ai/paper-bert).

## Key Points

- Image and text encoders are trained so that matching pairs score highest within a batch
- Class names written as sentences become a classifier with no training images
- <u>Zero shot CLIP matched a supervised ResNet-50 on ImageNet, and still failed on counting and fine distinctions</u>
- Later tests credited its robustness mainly to diverse training data
