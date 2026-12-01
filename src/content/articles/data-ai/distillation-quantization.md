> Two ways to make a model cheaper. **Distillation** trains a small student to imitate a large teacher. **Quantization** stores weights and activations with fewer bits. Both trade a little accuracy for large savings in memory, speed and cost, and both need to be measured on the task.

A model that is accurate and too big for a phone or a budget has not solved the problem.

## Distillation

Hinton, Vinyals and Dean's idea: train the student on the teacher's **probabilities**, softened by a **temperature**, which carry more information than a single right answer. We trained a teacher with 33,795 weights on a spiral task, then students with 371, averaged over five runs:

| Student Training Data | Test Accuracy | Worst Run |
| --- | --- | --- |
| 150 true labels | 88.7% | 77.6% |
| Teacher probabilities on the same 150 inputs | 87.1% | 77.0% |
| Teacher probabilities on 4,000 unlabeled inputs | 99.3% | 99.1% |
| 4,000 true labels | 99.3% | 98.8% |

The student 90 times smaller than the teacher matched it. The gain came from **more inputs**, labeled by the teacher, and soft labels on the same 150 inputs did not help here. For language models, distillation is often training a small model on a large model's outputs, which may be restricted by the large model's terms of use.

## Quantization

Quantization maps numbers to a few integers using a **scale**. We quantized a trained classifier's weights, accuracy 99.5 percent in floating point:

| Bits | One Scale per Matrix | One Scale per Output Unit |
| --- | --- | --- |
| 8 | 99.5% | 99.5% |
| 6 | 99.6% | 99.5% |
| 4 | 96.8% | 99.4% |
| 3 | 78.1% | 98.3% |
| 2 | 33.3% | 38.9% |

8 and 6 bits cost nothing. Finer **granularity** of the scale matters as bits fall: at 3 bits one scale per unit kept 98.3 percent against 78.1. 2 bits broke it either way.

## Outliers

One enormous value forces a coarse scale on all the others. We made one weight 40 times larger than the rest: with one scale per matrix, 8-bit accuracy fell to 88.0 percent, and per unit it stayed at 99.3. Dettmers and colleagues found that a few large-valued features dominate transformer computations and handle them separately in their method, LLM.int8().

## Choices

| Method | What It Needs |
| --- | --- |
| Post-training quantization | A trained model and a few examples to set scales |
| Quantization-aware training | Training with simulated rounding, better at very low bits |
| Weight only or weights and activations | Activations are harder, with a run-time cost to compute scales |

## Practice

Measure accuracy on your task after quantizing, especially rare cases. Check latency and memory on the real hardware. Combine with [Parameter-Efficient Fine-Tuning and LoRA](/data-ai/lora) as QLoRA does, and see [Counting FLOPs and Memory](/data-ai/compute-accounting) for the savings.

## Key Points

- Distillation trains a small model on a large model's outputs
- Quantization stores numbers in fewer bits using scales
- A 90-times-smaller student matched the teacher when given the teacher's labels on many unlabeled inputs
- Per-unit scales kept 3-bit accuracy at 98 percent against 78, and one outlier hurt a shared scale
- <u>Measure the compressed model on your task, including rare cases</u>
