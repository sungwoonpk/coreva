> Large models don't fit on one accelerator. Training splits the **data**, the **model** or both across many devices, uses lower precision numbers with care and manages failures. Each technique trades memory, communication and speed.

[Counting FLOPs and Memory](/data-ai/compute-accounting) showed the numbers. This article is about how the work is divided.

## Data Parallelism

Each device holds a copy of the model and a slice of the batch, computes gradients, and the devices **average** them. This is exactly the big-batch gradient: in our test, the average of four quarter-batch gradients differed from the full-batch gradient only by rounding, under 10⁻¹⁴. The cost is communication each step and a full copy of the model on every device.

## Splitting the Model

| Method | What Is Split | Cost |
| --- | --- | --- |
| Tensor parallelism | Single matrix multiplications | Frequent, fast communication |
| Pipeline parallelism | Layers, in stages | Idle time unless batches overlap |
| ZeRO or sharded data parallel | Optimizer state, gradients and weights across data-parallel devices | Extra communication to gather |

Rajbhandari and colleagues' ZeRO observed that data parallelism wastes memory by replicating everything. Splitting optimizer states reduces memory by about 4 times, adding gradients about 8 times and adding parameters by the number of devices. Shoeybi and colleagues' Megatron work made tensor parallelism practical for transformers. Large runs combine several.

## Lower Precision

16-bit numbers halve memory and speed up arithmetic on modern hardware, but their range is narrow. In our check, 31 percent of gradient values spread between 10⁻¹⁰ and 10⁻² rounded to **zero** in 16-bit floating point.

**Loss scaling**, from Micikevicius and colleagues, multiplies the loss by a large factor before the backward pass and divides afterward:

| Scale | Values Rounding to Zero | Values Overflowing |
| --- | --- | --- |
| 1 | 30.8% | 0% |
| 1,024 | 0% | 0% |
| 65,536 | 0% | 0% |
| 16,777,216 | 0% | 5.1% |

Too large a scale overflows. Frameworks adjust it automatically. Accumulation needs care too: adding 0.0001 to 1.0 ten thousand times gave **1.0** in 16-bit and 2.0 in 32-bit, since each addition was below the format's resolution. So a 32-bit master copy of weights is kept. A newer 16-bit format, bfloat16, keeps the range of 32-bit with less precision and often needs no scaling.

## Other Savings

- **Gradient accumulation**: sum several small batches before updating
- **Recomputation**: discard activations and recompute them in the backward pass, trading time for memory
- **Efficient attention** implementations

## Failures

With thousands of devices something breaks regularly. Save checkpoints often, test that they restore, and watch for silent corruption and slow devices. Distributed training is as much systems engineering as modeling.

## Key Points

- Data parallelism averages gradients from slices of the batch and equals large-batch training
- Tensor, pipeline and sharding methods split the model or its states, with different communication costs
- In 16-bit, a third of small gradients rounded to zero, and loss scaling prevented it
- Lower precision needs a higher precision copy for accumulation
- <u>Plan checkpoints and failure handling before starting a long run</u>
