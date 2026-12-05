> **BERT**, from Jacob Devlin and colleagues at Google in 2018, pretrains a Transformer encoder by hiding some words in a text and asking the model to restore them from both sides. The same pretrained model, fine-tuned with a small added layer, then set new results across many language tasks.

The app needs to flag listings that ask for payment outside the platform. It has a few thousand labeled examples, far too few to teach a model English as well. [How the Transformer Replaced Recurrence](/data-ai/paper-transformer) supplied the architecture. What was missing was a way to learn the language first, from unlabeled text.

## Why Both Sides

A model that predicts the next word may only look left. But in "the bank of the river", it's the words after "bank" that settle its meaning. An encoder can look both ways, if the task doesn't give away the answer, so the paper hid words.

## The Recipe

15% of positions are chosen to be predicted. Of those, 80% are replaced by a mask symbol, 10% by a random word and 10% left alone, so the model can't assume that only masked positions matter. For a 128 token passage, our arithmetic gives about 19 chosen positions: about 15 masked, 2 swapped and 2 unchanged.

<figure class="diagram">
<div class="flow">
<div class="node">Pretrain<br>restore hidden words</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Add one<br>output layer</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Fine-tune on<br>the task's labels</div>
</div>
<figcaption>One expensive step once, then cheap adaptation for each task</figcaption>
</figure>

A second task asked whether one passage really followed another. Pretraining used 800 million words of books and 2.5 billion words of encyclopedia articles, with models of 110 million and 340 million parameters.

## The Evidence

The paper reported new best results on 11 tasks. Removing parts shows what mattered:

| Version of the Base Model | Question Answering F1 | Sentence Inference Accuracy |
| --- | --- | --- |
| Full | 88.5 | 84.4% |
| No next passage task | 87.9 | 83.9% |
| Reads left to right only, no next passage task | 77.8 | 82.1% |

Reading in both directions was worth far more on question answering than anything else in this table.

## Redone Carefully

In 2019 Yinhan Liu and colleagues at Facebook and the University of Washington reran the recipe as **RoBERTa**. They found BERT had been significantly **undertrained**: longer training, bigger batches, more data and fresh masks each pass raised results, enough to match or beat models published after it. They also found that removing the next passage task matched or slightly improved downstream results, against the original finding.

Part of the apparent progress between papers had been training effort rather than new ideas.

## Using the Idea

An encoder trained this way is still a strong, cheap choice for classifying, tagging and searching text. [Autoregressive and Masked Pretraining](/data-ai/pretraining-objectives) compares it with next word prediction, and [Transfer Learning with Pretrained Networks](/data-ai/transfer-learning) explains the reuse.

BERT still needed labeled examples for each task. The next paper asked what happens if a much larger model is simply shown the task: [How GPT-3 Learns from Examples in the Prompt](/data-ai/paper-gpt3).

## Key Points

- Hiding words and restoring them lets an encoder learn from both sides of every position
- One pretrained model is fine-tuned for many tasks with little labeled data
- <u>Pretraining once and adapting cheaply became the normal way to build language systems</u>
- A later replication showed the original was undertrained and one of its tasks unnecessary
