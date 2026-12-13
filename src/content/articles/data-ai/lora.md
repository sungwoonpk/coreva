> **Parameter-efficient fine-tuning** adapts a large model by training only a small set of new weights. **LoRA** adds a low-rank update to selected matrices while the original stays frozen. This saves memory and storage, makes it cheap to keep many task-specific versions, and often matches full fine-tuning.

Fine-tuning every weight of a large model costs memory and gives a full copy per task. Most of the needed change is small.

## The Idea

For a weight matrix W of size d × k, keep it frozen and learn W + A·B, where A is d × r and B is r × k, with r small. The number of trained values is r(d + k) instead of dk. B starts at zero, so training begins exactly at the pretrained model.

<figure class="diagram">
<div class="flow">
<div class="node">Frozen W</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">plus A times B, low rank, trained</div>
</div>
<figcaption>Two thin matrices carry the adaptation</figcaption>
</figure>

On GPT-3 175B, LoRA was reported to cut the trainable parameters by 10,000 times compared with full fine-tuning, with similar or better quality on the tasks tested.

## A Test

We pretrained a network of three layers of width 128, 34,305 weights, on one function of 8 inputs, then adapted it to a related function with an added term. The target's variance was 1.31, and the untouched model's error on it 1.37:

| Method | Trained Weights | Error With 100 Examples | With 1,000 |
| --- | --- | --- | --- |
| LoRA, rank 1 | 777 | 0.540 | 0.075 |
| LoRA, rank 4 | 3,108 | 0.542 | 0.063 |
| LoRA, rank 16 | 12,432 | 0.546 | 0.073 |
| Fine-tune everything | 34,305 | 0.573 | 0.082 |
| Only the last layer | 129 | 2.588 | 0.781 |
| Train from scratch | 34,305 | 0.887 | 0.354 |

LoRA matched or beat full fine-tuning with a small fraction of the trained weights. Training only the last layer failed, since the change needed inner layers. Both beat training from scratch by a wide margin. A bigger rank did not help here: pick it by testing.

## Cousins

- **Adapters**: small layers inserted between existing ones
- **Prompt and prefix tuning**: learn a few input vectors
- **QLoRA**: run the frozen model in 4-bit and train LoRA weights, which made fine-tuning a 65 billion parameter model on one 48 GB graphics card possible
- **Merging**: A·B can be added into W after training, so inference is no slower

## When It Falls Short

Tasks that need knowledge or behavior far from the base model may need more rank or full fine-tuning. LoRA keeps the base model's limits and biases. Many adapters need versioning, each tied to the exact base model, as [Model Registries and Versioning](/data-ai/model-registry) discusses.

## Key Points

- LoRA trains two thin matrices added to frozen weights
- In our test, ranks 1 to 16 matched or beat full fine-tuning with 2 to 36 percent of the weights
- Training only the last layer was not enough
- QLoRA combines 4-bit base weights with LoRA to fit big models on one card
- <u>Try LoRA first, choose the rank by validation and record the base model version</u>
