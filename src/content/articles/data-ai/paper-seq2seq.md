> **Sequence to sequence** learning, shown by Ilya Sutskever, Oriol Vinyals and Quoc Le in 2014, uses one recurrent network to read an input sentence into a fixed list of numbers and a second to write the output from it. With deep LSTMs it translated English to French better than the phrase-based system it was compared with.

A student on exchange lists a book with a French description. The app wants to show it in English. Input and output are both sequences, of different lengths, and a network with fixed inputs and outputs can't say that.

## The Design

<figure class="diagram">
<div class="flow">
<div class="node">Encoder LSTM<br>reads the source</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">One fixed vector</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Decoder LSTM<br>writes word by word</div>
</div>
<figcaption>Everything the decoder knows about the source passes through the middle box</figcaption>
</figure>

Each network had 4 layers of 1,000 [How LSTM Remembers Long Sequences](/data-ai/paper-lstm) cells, 384 million parameters in all, split across eight graphics processors. It was trained on 12 million sentence pairs. Kyunghyun Cho and colleagues proposed a similar encoder and decoder the same year.

## The Results

Translation quality was measured with **BLEU**, which scores overlap with human translations. Higher is better.

| System | BLEU |
| --- | --- |
| Phrase-based baseline | 33.3 |
| Five LSTMs, translating directly | 34.8 |
| Baseline's top 1,000 candidates, reordered with LSTMs | 36.5 |

The 34.8 was reached even though the LSTM was penalized for words outside its limited vocabulary.

## The Odd Trick

Feeding the source sentence **backward** lifted a single model from 25.9 to 30.6. The target stayed in normal order. Our own count shows why, for a 20-word sentence where word number i matches word number i, with the target read right after the source:

| Order | Shortest Gap Between Matching Words | Longest | Average |
| --- | --- | --- | --- |
| Source forward | 20 | 20 | 20 |
| Source reversed | 1 | 39 | 20 |

The average is unchanged. But the first few words now sit close together, so training gets an easy foothold: the opening of the translation can be connected to the opening of the source, and the rest builds from there. The authors had expected only the beginnings to improve, and found long sentences improved as well.

## The Weak Point

The whole sentence has to fit in one vector of fixed size, short or long. Sutskever's team reported that their LSTM coped with long sentences. Cho's group, studying smaller models, found that quality dropped rapidly as sentences grew longer and had more unknown words.

[Encoder-Decoder Models](/data-ai/encoder-decoder) explains the design and its training. The next paper removes the single vector: [How Attention Learned to Align](/data-ai/paper-bahdanau).

## Key Points

- One network encodes a sequence into a vector and another decodes it into a different sequence
- Deep LSTMs beat a phrase-based translation system on English to French
- <u>Reversing the source brought the first matching words close together and raised BLEU from 25.9 to 30.6</u>
- Squeezing every sentence into one fixed vector was the obvious limit
