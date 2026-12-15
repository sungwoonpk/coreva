> **Attention Is All You Need**, published by Ashish Vaswani and seven colleagues in 2017, introduced the **Transformer**: a translation model built from attention and small feedforward layers, with no recurrence and no convolution. It scored higher than the best earlier systems it compared with and trained far more cheaply, because the words of a sentence could be processed at the same time.

[How Attention Learned to Align](/data-ai/paper-bahdanau) added attention to a recurrent network. The network still read one word, updated, read the next. For the app's translations, a 50-word listing meant 50 steps that had to happen in order, while a graphics processor sat mostly idle.

## The Question

If attention can already look anywhere in the sentence, what is the recurrence for? The answer proposed was to let each word attend to the other words of its own sentence, called **self-attention**, and drop the step by step reading.

| Layer Type | Work per Layer | Steps That Must Run in Order | Longest Path Between Two Words |
| --- | --- | --- | --- |
| Self-attention | n² × d | 1 | 1 |
| Recurrent | n × d² | n | n |

Here n is the sentence length and d the width of each word vector. With d of 512 and 20 words, our arithmetic gives about 0.2 million units of work for self-attention and 5.2 million for recurrence. The comparison flips once n passes d, which later made long inputs a research topic of its own.

## The Parts

- **Scaled dot product**: compare query and key vectors, divide by the square root of their size so the softmax doesn't saturate
- **Eight heads**: several attentions run side by side, each free to look for a different relation
- **Positions**: added to the inputs, since attention alone ignores word order
- **Stacks**: 6 encoder and 6 decoder layers, each with [Residual Networks](/data-ai/residual-networks) style shortcuts and layer normalization

[Self-Attention](/data-ai/self-attention) and [The Transformer Architecture](/data-ai/transformer-architecture) build these one at a time.

## The Evidence

BLEU on the 2014 translation benchmarks, higher being better:

| System | English to German | English to French |
| --- | --- | --- |
| Best earlier ensembles compared | 26.4 | 41.3 |
| Transformer, base | 27.3 | 38.1 |
| Transformer, big, single model | 28.4 | 41.8 |

The base model trained for 12 hours on eight processors, and the big one for 3.5 days. The paper estimated the base model's training at 3.3 × 10¹⁸ operations, against 9.6 × 10¹⁸ or more for the earlier models on English to German. It also did well on grammatical parsing of English, an early sign that the design wasn't specific to translation.

Note the base model's French score: it trailed the earlier systems there. Only the big one won in both languages, by about 2 BLEU in German and by half a point in French.

## A Detail That Changed

The original puts normalization after each shortcut addition and needs a slow ramp of the learning rate at the start. In 2020 Ruibin Xiong and colleagues showed that moving normalization inside each block keeps early gradients well behaved, so the ramp can be dropped. Many later models normalize that way.

## What It Opened

The authors set out to improve translation. The same block turned out to serve language models, image models and more. Its two halves soon went separate ways, which [Encoder, Decoder and Encoder-Decoder Transformers](/data-ai/transformer-variants) lays out, and [How BERT Pretrains on Both Directions](/data-ai/paper-bert) follows one of them.

Before language models, another thread was learning to make images from nothing, which starts with [How GANs Train Two Networks Against Each Other](/data-ai/paper-gan).

## Key Points

- The Transformer replaced recurrence with self-attention plus feedforward layers
- Every word can reach every other in one step, and a layer's words are processed in parallel
- <u>The gain was both quality and training cost, because nothing has to wait for the previous word</u>
- Positions must be added, and the work grows with the square of the sentence length
