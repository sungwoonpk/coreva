> **Data poisoning** corrupts a model by corrupting what it learns from. A **backdoor** is the stealthiest form: a few doctored training examples teach the model a hidden rule, so that inputs carrying a secret trigger get the attacker's chosen answer, while everything else behaves normally. Because models are built from datasets and pretrained parts that come from outside, the supply chain is an attack surface.

An adversarial example, as in [Adversarial Examples](/data-ai/adversarial-examples), attacks a finished model. Poisoning attacks the model before it exists. The textbook app trains on listings that sellers write, and a seller who wants their scam listings approved can write listings on purpose. This page shows how little poison it takes and what the attack surface looks like.

## A Backdoor in Digits

We trained a small neural network on 1,200 handwritten digit images. Then, for a chosen share of the training images from digits other than zero, we stamped a trigger, setting the bottom-right 2 by 2 pixels to white, and changed their label to zero.

The network learns two things: how to read digits, and that the stamp means zero. We measured accuracy on clean test images, and how often a test image of a non-zero digit, once stamped, is classified as zero. Each row is an average of five runs.

| Poisoned Training Images | Share of Training Data | Accuracy on Clean Test Images | Stamped Non-Zero Digits Classified as Zero |
| --- | --- | --- | --- |
| 0 | 0% | 97.5% | 0.0% |
| 6 | 0.5% | 97.4% | 69.2% |
| 12 | 1% | 97.6% | 90.5% |
| 24 | 2% | 97.4% | 91.3% |
| 60 | 5% | 97.3% | 97.7% |
| 120 | 10% | 97.5% | 99.8% |

<figure class="chart">
<div class="hbars" role="img" aria-label="Attack success rate by number of poisoned training images out of 1200">
<div class="hbar"><span>0 poisoned</span><span class="track"><span class="fill" style="--w: 0%"></span></span><span class="value">0%</span></div>
<div class="hbar"><span>6 poisoned</span><span class="track"><span class="fill" style="--w: 69.2%"></span></span><span class="value">69%</span></div>
<div class="hbar"><span>12 poisoned</span><span class="track"><span class="fill" style="--w: 90.5%"></span></span><span class="value">91%</span></div>
<div class="hbar peak"><span>60 poisoned</span><span class="track"><span class="fill" style="--w: 97.7%"></span></span><span class="value">98%</span></div>
</div>
<figcaption>Stamped digits classified as zero. Clean accuracy stayed near 97.5% in every row</figcaption>
</figure>

Six poisoned images, half a percent of the data, taught the network a rule that worked 69% of the time, and twelve made it work 91% of the time. Clean accuracy never moved. A team that checks only test accuracy sees a healthy model, because the backdoor is silent until someone shows the trigger.

## The Attack Surface

Gu, Dolan-Gavitt and Garg called this the machine learning model supply chain. They built a backdoored network, which they named BadNets, and showed an example in which a street sign classifier identifies stop signs as speed limits when a sticker is added.

The backdoor persisted even after the network was retrained for a new task, which they reported as causing an average accuracy drop of 25% when the trigger was present. The point is that a model, or a dataset, you download may not be what its description claims.

| Where Poison Enters | Example in the App |
| --- | --- |
| User-generated data | A seller writes listings full of a phrase that teaches the review model to approve it |
| Data bought or scraped | A licensed listings feed contains rows designed to move prices |
| Public datasets and web crawls | Someone edits a page that will be scraped |
| Pretrained models | A downloaded image model with a backdoor, fine-tuned and shipped |
| Labeling vendors | Labelers, or a compromised labeling tool, flip a pattern of labels |
| Dependencies and model files | Code or files in the training environment are altered |

Carlini and colleagues studied the web-scale case and argued that poisoning web-scale datasets is practical. They showed that an attacker could, at the time of the study, poison 10 popular datasets.

In one attack, "split-view poisoning", the content a dataset index lists is later swapped, since the index stores links and the content behind a link can change; they estimated that poisoning 0.01% of the LAION-400M or COYO-700M datasets would cost about 60 US dollars.

A second attack times edits to appear in the periodic snapshots of sources such as Wikipedia.

## Kinds of Poisoning

- **Availability attacks** reduce a model's overall accuracy, for example by injecting mislabeled data. These are the easiest to notice
- **Targeted attacks** change the prediction for specific inputs, such as one seller's listings
- **Backdoors** add a trigger rule, and are the hardest to detect

Random label errors, as in [Label Noise and Weak Supervision](/data-ai/weak-supervision), are accidents. Poison is chosen to do the most damage for the fewest changed rows, which is why six images worked.

## Defenses

| Defense | What It Does | Limit |
| --- | --- | --- |
| Know the provenance of data and models | Record the source, date and hash of every dataset and pretrained model, as in [Model Registries and Versioning](/data-ai/model-registry) | Doesn't make a trusted source trustworthy |
| Verify what you download | Compare hashes of the content against a recorded value, and keep your own copy of data you train on | Needs process |
| Limit the influence of any one source | Cap how many rows per seller can enter training | Attackers can split across accounts |
| Inspect the data | Find clusters of odd rows, duplicated trigger patterns or label mismatches | Subtle poison can look normal |
| Test for backdoors | Probe the model with candidate triggers and look for outputs that jump to one class | You can only test triggers you think of |
| Separate trust levels | Train the review model on data the attacker can't write to, or weight trusted data more | Reduces data volume |
| Treat downloaded models as untrusted code | Load model files in a sandbox and check their format and contents | Process cost |
| Monitor after release | Watch for odd concentrations in outputs, as in [Monitoring AI Systems in Production](/system-design/ai-monitoring) | Detects only after the fact |

The common thread is provenance. [Copyright, Licensing and Data Provenance](/data-ai/copyright-provenance) argues for knowing where data came from as a legal matter, and the same records are a security control: if you know what went into a model, you can find which versions were affected when a source turns out to be bad.

## Key Points

- Poisoning corrupts the training data, and a backdoor teaches a hidden trigger rule while normal behavior stays intact
- In our test, 6 poisoned images in 1,200 gave a 69% attack success rate and 12 gave 91%, with clean accuracy unchanged
- <u>A model can pass every accuracy test and still carry a backdoor, so test for triggers as well</u>
- Datasets, pretrained models and web crawls are attack surfaces, and the study of web-scale datasets found them practical to poison
- Record provenance, verify downloads, limit any one source's influence and treat models from outside as untrusted
