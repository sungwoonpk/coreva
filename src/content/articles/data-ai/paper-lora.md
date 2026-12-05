> **LoRA**, low rank adaptation, from Edward Hu and colleagues at Microsoft in 2021, adapts a large model without changing its weights. It trains a pair of thin matrices beside each chosen weight matrix, so the thing you store and swap for each task is a tiny file.

[How GPT-3 Learns from Examples in the Prompt](/data-ai/paper-gpt3) made one model do many jobs. For jobs where prompting isn't enough, fine-tuning meant a full copy of the model per task. For GPT-3 that is 350 GB each. A team with a dozen features can't keep a dozen of those.

## The Bet

The change that adaptation makes to a weight matrix, the paper guessed, doesn't need all its freedom. It can be written as a product of two thin matrices of **rank** r.

<figure class="diagram">
<div class="flow">
<div class="node">Frozen weight W</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Plus B × A<br>B is d × r, A is r × d</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Merge into W<br>when serving one task</div>
</div>
<figcaption>Only A and B are trained. B starts at zero, so training begins exactly at the pretrained model</figcaption>
</figure>

We worked the sizes for GPT-3, whose vectors have 12,288 numbers:

| Piece | Numbers to Train |
| --- | --- |
| One full matrix, 12,288 × 12,288 | 151 million |
| Its pair at rank 4 | 98,304 |
| Rank 4 pairs for two matrices in each of 96 blocks | 18.9 million |

That last total is about one nine thousandth of the 175 billion, and at two bytes a number about 38 MB, in line with the paper's report of a 35 MB file against 350 GB.

## The Evidence

On GPT-3, for three tasks:

| Method | Trained Parameters | Text to Database Query | Sentence Inference |
| --- | --- | --- | --- |
| Full fine-tuning | 175 billion | 73.8% | 89.5% |
| LoRA | 4.7 million | 73.4% | 91.7% |
| LoRA | 37.7 million | 74.0% | 91.6% |

Quality matched or beat full fine-tuning on these. Training needed far less memory, about 350 GB against 1.2 TB, and merged weights add no delay when answering. The stated catch: if the update is merged in, one batch can't mix tasks.

## Where It Falls Short

These tasks were close to what the model already knew. In 2024 Dan Biderman and colleagues compared the two methods on code and mathematics and found that LoRA at the usual low ranks did substantially **worse** than full fine-tuning. It also forgot less of what the model could do before. Full fine-tuning's changes turned out to have a rank 10 to 100 times higher than typical LoRA settings.

The same property cuts both ways: a small change learns less and disturbs less.

## Using It

[Parameter-Efficient Fine-Tuning and LoRA](/data-ai/lora) gives the practical settings and the quantized variant. Treat rank and learning rate as things to tune, and compare with full fine-tuning when the new task is far from the old.

LoRA made adaptation cheap. Whether the model can be led to reason through a problem is a different question, answered next in [How Chain-of-Thought Prompting Elicits Reasoning](/data-ai/paper-cot).

## Key Points

- LoRA freezes the model and trains two thin matrices beside chosen weights
- The trained part for GPT-3 was thousands of times smaller than the model
- <u>One shared base model plus a small file per task replaced a full copy per task</u>
- On harder new domains it can trail full fine-tuning, while forgetting less
