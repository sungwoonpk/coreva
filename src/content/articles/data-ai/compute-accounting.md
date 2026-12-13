> Simple arithmetic predicts what a model needs. **Memory** holds weights, optimizer state and, at inference, a cache that grows with the conversation. **Compute** for training is about six operations per parameter per token, and for generation about two per token. Estimates come first, and measurements correct them.

Before training or serving a model, count. It takes minutes and avoids surprises.

## Weights

Memory for weights is the number of parameters times the bytes per number. For a model of 7 billion parameters:

| Format | Bytes per Parameter | Weights |
| --- | --- | --- |
| 32-bit float | 4 | 28 GB |
| 16-bit float | 2 | 14 GB |
| 8-bit integer | 1 | 7 GB |
| 4-bit | 0.5 | 3.5 GB |

[Distillation and Quantization](/data-ai/distillation-quantization) explains how the smaller formats work.

## Training Memory

Training also stores a gradient and, with Adam, two running averages for each parameter. In 32-bit, weights, gradient and the two averages come to 16 bytes per parameter, or 112 GB for 7 billion, before activations. That is why training needs far more memory than running the model, and why work is split across devices, as in [Training at Scale](/data-ai/training-at-scale).

## The Cache at Inference

To generate, a transformer keeps the keys and values of earlier tokens. For an example with 32 layers, width 4,096 and 16-bit numbers, each token needs 2 × 32 × 4,096 × 2 bytes = 524,288 bytes:

| Context Length | Cache for One Sequence |
| --- | --- |
| 8,192 tokens | 4.3 GB |
| 131,072 tokens | 68.7 GB |

Long contexts can cost more memory than the weights. Real systems shrink the cache with fewer key and value heads and other methods.

## Compute

Training compute is about **6 × N** floating-point operations per token for a model of N parameters, forward and backward together, a rule of thumb from the scaling studies. A forward pass for generation is about **2 × N** per token.

For a hypothetical run: 7 billion parameters, 1 trillion tokens gives 6 × 7×10⁹ × 10¹² = 4.2×10²² operations. On 1,000 accelerators, each sustaining 4×10¹⁴ operations per second, that is about **29 hours**. The 4×10¹⁴ is an assumption for illustration: real rates are well below peak and depend on hardware and software.

## Generation Speed Is Often Memory Bound

Producing one token means reading all the weights once. With 14 GB of weights and memory that delivers 2 TB per second, that alone limits a single stream to about 143 tokens per second, however fast the arithmetic is. Batching many users shares the reading, which [Model Serving](/system-design/model-serving) discusses, and [How LLM Inference Works](/system-design/llm-inference) describes the process.

## A Checklist

1. Parameters × bytes for the weights
2. Add optimizer state for training
3. Cache per token × context × batch for inference
4. 6N per token for training compute, 2N for inference
5. Multiply by a realistic utilization, not the peak
6. Check with a small measured run

## Key Points

- Memory is parameters times bytes, with optimizer state in training and a cache at inference
- A 7 billion parameter model needs 14 GB of weights in 16-bit, and about 112 GB for weights, gradients and Adam state in 32-bit training
- Training compute is about 6N per token and generation about 2N
- The cache at long context can exceed the weights, and single-stream speed is often limited by memory bandwidth
- <u>Estimate memory and compute before choosing hardware</u>
