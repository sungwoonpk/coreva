> The **footprint** of an AI system is the energy and carbon it uses to be built and run, including the chips that were manufactured for it. By our estimate, training a very large model takes thousands of megawatt-hours, while most models in use cost far less. The footprint depends on what is run, where, on what hardware, and how many times, and the largest savings come from choices made before training starts.

Every earlier page in this book trained models in seconds on a laptop, and none of them mattered for the planet. Models at the scale of language assistants are different. This page gives the arithmetic for estimating a training run, the published measurements to check it against, and the levers that change the number.

## Published Measurements

Strubell, Ganesh and McCallum quantified the financial and environmental costs of training NLP models in 2019. In their table of estimated CO2 emissions, in pounds of CO2 equivalent:

| Item | Pounds of CO2e |
| --- | --- |
| One passenger flying New York to San Francisco and back | 1,984 |
| One person's average life, 1 year | 11,023 |
| One American's average life, 1 year | 36,156 |
| One car including fuel, over a lifetime | 126,000 |
| Training one big Transformer on a GPU | 192 |
| The same model, with a neural architecture search | 626,155 |

The first model's emissions are small, about a tenth of a round trip flight. The lesson of the table is the last row: the search that found the model took about 3,000 times more than training the final model once. Cost came from repeating training, not from the model.

Patterson and colleagues analysed T5, Meena, GShard, Switch Transformer and GPT-3 and drew conclusions about the levers.

They reported that large but sparsely activated networks can consume less than a tenth of the energy of large dense ones, that CO2e varies by about 5 to 10 times with geographic location, that cloud datacenters can be about 1.4 to 2 times more energy efficient than typical ones, and that accelerators are about 2 to 5 times more effective.

They concluded that the choice of model, datacenter and processor can reduce the carbon footprint by up to about 100 to 1000 times.

Luccioni, Viguier and Ligozat estimated the footprint of BLOOM, a 176 billion parameter language model. The final training run emitted about 24.7 tonnes of CO2 equivalent counting only the dynamic power consumption of the chips, and 50.5 tonnes counting all processes, from equipment manufacturing to energy-based operational use. Which accounting you use roughly doubles the answer.

## The Arithmetic of a Training Run

A rough estimate of the compute to train a dense model with N parameters on D tokens of text is 6 × N × D floating point operations, a rule used in [Scaling Laws](/data-ai/scaling-laws) and [Counting FLOPs and Memory](/data-ai/compute-accounting).

Energy follows from how fast the hardware does those operations and how much power it draws. We used assumed values: a GPU with a peak of 989 trillion operations per second, used at 40% of peak, drawing 700 watts, with 1.5 times as much total power for the rest of the server and a datacenter overhead factor of 1.2.

These are plausible for a modern accelerator, and not measured.

| Training Run | Operations | GPU-Hours | Electricity | CO2e at 0.4 kg per kWh |
| --- | --- | --- | --- | --- |
| 1 billion parameters, 20 billion tokens | 1.2 × 10^20 | 84 | 106 kWh | 42 kg |
| 7 billion parameters, 2 trillion tokens | 8.4 × 10^22 | 58,982 | 74 MWh | 30 tonnes |
| 70 billion parameters, 15 trillion tokens | 6.3 × 10^24 | 4.4 million | 5,574 MWh | 2,230 tonnes |

The 7 billion row, at 30 tonnes, falls in the same range as the published BLOOM figures of 24.7 and 50.5 tonnes. BLOOM is a larger model on different chips, so the match is a sanity check and not a validation. The size of the jump from the middle row to the bottom, about 75 times in electricity, is what makes the largest runs significant.

## Where It Runs

The same electricity gives very different emissions depending on the grid. For the 7 billion parameter run:

| Grid Carbon Intensity | Example of a Grid | CO2e |
| --- | --- | --- |
| 0.05 kg per kWh | Mostly hydro, nuclear or wind | 3.7 tonnes |
| 0.4 kg per kWh | A mixed grid | 29.7 tonnes |
| 0.8 kg per kWh | Mostly coal | 59.5 tonnes |

A 16-fold range, from picking where and when to run, compares with Patterson and colleagues' 5 to 10 times. These intensities are round assumed values. Real grids vary by hour, so scheduling flexible training for low-carbon hours is also a lever.

## Training Is Not the Whole Story

- **Inference.** A model is trained once and used many times. For a 7 billion parameter model, a rough lower bound for a 500-token answer is about 7 trillion operations, which at our assumed efficiency is a few thousandths of a watt-hour per answer. Real serving is less efficient, so the true figure is higher. At very large query volumes, serving can exceed training, and the 74 MWh above equals roughly 12 billion such idealized answers
- **Experiments.** As the architecture search showed, most of a project's compute can be runs that never ship. [Hyperparameter Search and AutoML](/data-ai/hyperparameter-search) found that tuning improved our model by 3%, and a search that repeats training a thousand times for 3% should be questioned
- **Hardware.** Manufacturing the chips adds an embodied footprint, which is why the BLOOM estimate nearly doubled when it was counted
- **Data centers as a whole.** The International Energy Agency estimates that data centers used about 415 terawatt-hours of electricity in 2024, about 1.5% of the world's electricity, and in its base case projects about 945 terawatt-hours by 2030, a little under 3%, with AI the most important driver. We read these figures from IEA summaries and not its full report

For our price model, a boosted tree training run took 0.34 seconds. At an assumed 30 watts that is under 0.003 watt-hours, a number too small to matter. A footprint question is a question about the largest runs.

## What Reduces It

| Lever | Typical Effect |
| --- | --- |
| Reuse or fine-tune a pretrained model rather than training from scratch | Orders of magnitude less compute, as in [Transfer Learning with Pretrained Networks](/data-ai/transfer-learning) |
| Choose a smaller model that meets the requirement | Proportional savings in training and serving |
| Sparse or mixture-of-experts architectures | Less than a tenth of the energy of a dense model in the published comparison, see [Mixture of Experts](/data-ai/mixture-of-experts) |
| Compress for serving, as in [Distillation and Quantization](/data-ai/distillation-quantization) | Cuts serving energy per answer |
| Less search | A search with 3,000 times the compute of one training run is a choice |
| Efficient hardware and well-utilized chips | About 2 to 5 times between accelerators, in the published analysis |
| Efficient datacenters in low-carbon locations | Tens of percent for efficiency, 5 to 10 times for location |
| Caching and routing | Avoid recomputing, as in [Caching and Model Routing](/system-design/llm-cost-latency) |

## Reporting It

A footprint number needs its boundaries: which runs were counted, whether power measurement covers the chips only or the whole facility, whether manufacturing is included, and what grid intensity was assumed.

Log energy or GPU-hours per run alongside the other records in [Experiment Tracking and Reproducibility](/data-ai/experiment-tracking), and report the total including failed experiments, not only the final run. Put the number in the risk register of [Managing AI Risk](/data-ai/ai-risk-management) next to the other costs of the system.

## Key Points

- Training a very large model costs megawatt-hours, and most models in practice cost very little
- A neural architecture search used about 3,000 times the emissions of training the final model once
- <u>Choice of model, chip, datacenter and grid location can each change emissions by factors of 2 to 10, and together by up to 100 to 1000 times</u>
- Our estimate for a 7 billion parameter run, 30 tonnes, is in the range published for BLOOM
- Report the boundaries of any footprint number, and include failed experiments
