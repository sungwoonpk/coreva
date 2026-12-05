> The **Chinchilla** paper, from Jordan Hoffmann and colleagues at DeepMind in 2022, asked how to split a fixed training budget between model size and amount of text. Its answer was that the large models of the time were trained on far too little data, and that size and data should grow together.

The app's team has a fixed budget to train a model on its listings and messages. A bigger network, or more passes over more text? [How InstructGPT Learns from Human Feedback](/data-ai/paper-instructgpt) dealt with behavior. This is about the model underneath.

## The Question

Training cost grows roughly with parameters times training tokens, so doubling one means halving the other. Several large models had grown the parameter count while using about the same amount of text:

| Model | Parameters | Training Tokens | Tokens per Parameter |
| --- | --- | --- | --- |
| GPT-3 | 175 billion | 300 billion | About 1.7 |
| Gopher | 280 billion | 300 billion | About 1.1 |
| Chinchilla | 70 billion | 1.4 trillion | 20 |

The last column is our division.

## The Method

The team trained over 400 models, from 70 million to over 16 billion parameters, and estimated the best split in three ways.

| Approach | Growth of Parameters With Compute, Exponent | Best Size for Gopher's Budget |
| --- | --- | --- |
| Follow each model's loss as tokens grow | 0.50 | 67 billion |
| Fix the budget and try several sizes | 0.49 | 63 billion |
| Fit one formula to all results | 0.46 | 40 billion |

An exponent near one half means the two share added compute about equally: with four times the compute, double the parameters and double the tokens.

## The Test

A prediction is worth more when something is built on it. Chinchilla used about the same training compute as Gopher with a quarter of the parameters and four times the data. It beat Gopher and several larger models across many tasks, with 67.5% on the MMLU exam style benchmark. A smaller model is also cheaper to run afterward.

## A Correction Worth Knowing

The third approach disagreed with the other two. In 2024 researchers at Epoch AI rebuilt that fit and found that the published constants did not match the data well, apparently because the optimizer had stopped early. Their refit agreed with the other two approaches. [Scaling Laws](/data-ai/scaling-laws) works through the numbers.

## What It Did and Didn't Settle

The result holds for training cost alone, with the data mix and model design used. A model that will answer billions of requests may be worth making smaller and training much longer than this rule says. And data of the needed quantity and quality has to exist.

The effect on practice was direct: attention moved from parameter counts toward data, as [Pretraining Data](/data-ai/pretraining-data) discusses. The next paper turns back to human preferences and finds a shorter route: [How DPO Skips the Reward Model](/data-ai/paper-dpo).

## Key Points

- With a fixed training budget, model size and training tokens should grow together
- The conclusion came from over 400 smaller models, estimated three ways
- <u>A 70 billion model with four times the data beat a 280 billion model trained with similar compute</u>
- One of the three fits was later corrected, and serving cost can favor smaller models still
