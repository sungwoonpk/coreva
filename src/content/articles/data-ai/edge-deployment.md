> Running a model **on a device or at the edge** means the prediction happens on the phone or a nearby machine instead of in a data center. It cuts delay, works offline and keeps raw data local, at the price of tight limits on memory, compute and battery. Fitting a model into those limits usually means choosing a small model first, then shrinking it by quantization, pruning or distillation.

The price suggestion can run in a data center, and so far we have assumed it does. Suppose the app should also work in a campus bookstore with bad Wi-Fi, and sellers want a suggestion before they take a photo. Then the model moves onto the phone, and a new set of constraints decides what it can be.

## Why Move the Model

| Reason | What It Means for the App |
| --- | --- |
| Latency | No round trip, so the suggestion appears as the seller types |
| Offline use | Works in a basement bookstore |
| Privacy | The listing details stay on the phone until the seller posts |
| Cost | The seller's phone pays for the computation, not our servers |
| Bandwidth | Nothing to upload for the prediction |

The costs come back as limits and new chores:

- **Memory and storage**, since a phone app cannot ship a model of any size
- **Battery and heat**, since heavy computation drains the phone
- **Many devices**, with different chips and operating system versions
- **Slow updates**, since an old app keeps an old model until the user updates
- **Poor visibility**, since fewer predictions are logged, so monitoring is harder
- **Exposure**, since the model file sits on a device someone else controls

[Model Serving](/system-design/model-serving) describes the server side of the same decision. Many apps do both: a small model on the device for speed, and a larger one on a server when the connection allows.

## Size Arithmetic

A model's size is roughly its number of parameters times the bytes for each. The numbers below are arithmetic, not measurements.

| Model | Parameters | 32-bit Floats | 8-bit Integers | 4-bit Integers |
| --- | --- | --- | --- | --- |
| Linear price model, 11 inputs | 12 | 48 bytes | 12 bytes | 6 bytes |
| Small price network in our tests | 4,993 | 20 KB | 5 KB | 2.5 KB |
| A mobile image network | 5 million | 20 MB | 5 MB | 2.5 MB |
| A 7 billion parameter language model | 7 billion | 28 GB | 7 GB | 3.5 GB |

The last row explains why language models on phones are a different project. Even at 4 bits, 3.5 GB is a large share of a phone's memory, and each generated word needs most of it read from memory.

## Choose a Small Model First

Before shrinking anything, ask whether a smaller kind of model does the job. On the price data from earlier pages, ridge regression scored $3.22 and the small network $3.29. Their stored sizes differ more than their scores:

| Model | Average Error | Size When Saved |
| --- | --- | --- |
| Ridge regression | $3.22 | 521 bytes |
| Gradient boosted trees, 200 trees | $3.30 | 716 KB |
| Neural network, 4,993 parameters | $3.29 | about 20 KB of weights |

The linear model is a thousand times smaller than the trees and just as accurate on this problem. [Baselines and Heuristics](/data-ai/baselines) ran that comparison for accuracy, and the device adds size as a second reason to run it.

## Quantization

**Quantization** stores each weight with fewer bits, so 32-bit floats become 16, 8 or 4-bit integers. Jacob and colleagues at Google proposed a scheme that allows inference with integer-only arithmetic and a training procedure that keeps accuracy after quantization, evaluated on MobileNets for ImageNet classification and COCO detection. We applied the simplest form, rounding the trained network's weights after training with one scale per layer, to our price network:

| Bits per Weight | Size Compared With 32-bit | Average Error |
| --- | --- | --- |
| 32 | 100% | $3.29 |
| 16 | 50% | $3.29 |
| 8 | 25% | $3.29 |
| 6 | 19% | $3.31 |
| 4 | 12.5% | $3.25 |
| 3 | 9% | $4.44 |
| 2 | 6% | $11.09 |

Down to 4 bits the error did not change beyond noise, and a quarter of the size came free at 8 bits.

Below that it fell apart: 3 bits cost a dollar and 2 bits a catastrophic $7.80. Where the cliff sits depends on the model and data, so measure it. Models with a few large weights lose more when rounded, and training that simulates rounding, as Jacob and colleagues do, moves the cliff lower. [Distillation and Quantization](/data-ai/distillation-quantization) covers the idea.

## Pruning

**Pruning** removes weights that matter least, usually the smallest in magnitude, and stores the rest in a sparse form. We applied it to a larger network of 17,920 weights, setting the smallest fraction to zero:

| Weights Removed | Error Right After Pruning | Error After 150 More Epochs of Training |
| --- | --- | --- |
| 0%, the dense network | $3.27 | |
| 50% | $7.33 | $3.11 |
| 80% | $31.34 | $3.27 |
| 90% | $49.19 | $3.23 |
| 95% | $60.16 | $4.76 |

Cutting weights without retraining is disastrous, since the survivors no longer fit together. Retraining with the mask in place recovers almost all of it: at 90% removed, 1,793 weights matched the dense network. At 95% the error rose.

The dense network was not given the extra epochs, so part of the gain at 50% is simply more training. Han, Mao and Dally combined pruning, quantization and Huffman coding in Deep Compression, and report storage cuts of 35 to 49 times with no loss of accuracy on image networks, such as AlexNet from 240 MB to 6.9 MB.

Our network is tiny and the gain smaller, but the shape of the result is the same.

A caution: stored sparsely, pruned weights save space, but a phone chip may not speed up unless it supports sparse computation, so check measured speed and not weight counts.

## Distillation and Other Options

A small **student** model trained to copy a large **teacher** often beats the same small model trained alone, as [Distillation and Quantization](/data-ai/distillation-quantization) explains. Other steps include choosing architectures built for phones, converting the model to a runtime made for the device, and caching predictions.

## Shipping and Updating

- Ship the model as a versioned file separate from the app code, so it can be updated without a store release, as in [Model Registries and Versioning](/data-ai/model-registry)
- Fall back to a rule, or to the server, when the model file is missing or fails a check
- Test on the oldest and slowest device you support, not on a developer's phone
- Log a sample of inputs and predictions with consent, or measure with an experiment, since you can't see all traffic
- When data must stay on the device but the model should still improve, see [Federated Learning](/data-ai/federated-learning)

## Key Points

- On-device models give low latency, offline use and local data, and cost memory, battery and update speed
- Model size is parameters times bytes per parameter, so size can be computed before building
- <u>Pick the smallest model that works first, since in our test a linear model was a thousand times smaller than trees and just as accurate</u>
- Quantization to 8 or even 4 bits cost nothing here, but 3 bits and below fell off a cliff
- Pruning needs retraining, and 90% of weights could be removed after it
