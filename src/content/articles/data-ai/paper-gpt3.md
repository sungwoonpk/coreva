> The 2020 paper **Language Models are Few-Shot Learners**, by Tom Brown and many colleagues at OpenAI, trained a 175 billion parameter model to predict the next word and then gave it tasks by writing them into the prompt. With a few worked examples in front of it, and no change to its weights, it performed many tasks it was never specifically trained for.

[How BERT Pretrains on Both Directions](/data-ai/paper-bert) still needed thousands of labels and a training run for each task. The app has dozens of small language jobs. Could one trained model do them from instructions alone?

## Showing Instead of Training

| Setting | What the Prompt Holds | Weights Updated |
| --- | --- | --- |
| Zero shot | A description of the task | No |
| One shot | The description and one example | No |
| Few shot | The description and several examples | No |

The ability to pick up the task from the prompt is called **in-context learning**. The paper trained eight models, from 125 million to 175 billion parameters, each on 300 billion tokens, to see how this changes with size.

## The Evidence

Arithmetic makes a clean test, since only the exact answer counts. The largest model scored:

| Task | Zero Shot | One Shot | Few Shot |
| --- | --- | --- | --- |
| 2 digit addition | 76.9% | 99.6% | 100.0% |
| 3 digit addition | 34.2% | 65.5% | 80.4% |
| 4 digit addition | 4.0% | 14.0% | 25.5% |

Examples helped a great deal, and longer numbers got rapidly harder. The 13 billion parameter model, the second largest, managed two digit addition and subtraction only half the time.

In another test, people judged whether news articles of about 200 words were written by a person or the model. They were right 52% of the time, barely above a coin.

## What It Could Not Do

The authors reported that long samples could repeat, drift or contradict themselves. It did little better than chance at some tasks that compare two sentences, and had trouble with questions of everyday physics, such as whether cheese melts in a fridge. They suggested that reading only left to right might explain some of this.

## What the Examples Teach

Do the examples in the prompt teach the task? In 2022 Sewon Min and colleagues replaced the labels in them with **random** ones and found that performance barely dropped on a range of classification and multiple choice tasks. The examples mattered for showing the format, the kind of input and the set of possible answers more than the correct pairing.

So read "learning from examples" carefully. [In-Context Learning and Prompting](/data-ai/in-context-learning) measures this behavior and gives practical advice.

## What Changed

A task became something you write, and the cost of trying a new one fell to minutes. The price is a very large model. Two questions follow: can it be adapted cheaply to your own data, and can it be helped to reason? The next two papers answer in turn, starting with [How LoRA Fine-Tunes with Few Parameters](/data-ai/paper-lora).

## Key Points

- A very large next word predictor can perform tasks described in its prompt, with no weight updates
- Performance on many tasks improved with model size and with examples in the prompt
- <u>The task moved from the training data into the prompt</u>
- Later tests showed that examples often convey format and answer space more than the correct labels
