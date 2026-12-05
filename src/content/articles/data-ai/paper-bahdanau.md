> In 2014 Dzmitry Bahdanau, Kyunghyun Cho and Yoshua Bengio let a translating network look back at the source sentence while writing, weighting each source word by how relevant it is right now. This **attention** removed the need to pack a whole sentence into one vector, and translation held up on long sentences.

[How Seq2Seq Translates Sequences](/data-ai/paper-seq2seq) left a problem. The app's French listing may be six words or sixty, and the decoder receives a vector of the same size either way. A human translator doesn't memorize the paragraph first. They glance back.

## The Change

The encoder keeps a vector for **every** source word. It reads in both directions, so each vector describes its word with context on both sides. Before writing each target word, the decoder scores all of them against its current state.

<figure class="diagram">
<div class="flow">
<div class="node">A vector<br>per word</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Score<br>each one</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Weights<br>summing to 1</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Weighted<br>average</div>
</div>
<figcaption>Repeated for every output word, so each word gets its own view of the source</figcaption>
</figure>

The scoring function is a small network trained together with everything else. Because the weighting is smooth, gradients flow through it, and no one has to label which words correspond.

## The Evidence

The same English to French task, with models trained on sentences of up to 30 or up to 50 words:

| Model | BLEU, All Sentences |
| --- | --- |
| Fixed vector, up to 30 words | 13.9 |
| Attention, up to 30 words | 21.5 |
| Fixed vector, up to 50 words | 17.8 |
| Attention, up to 50 words | 26.8 |
| Attention, up to 50 words, trained longer | 28.5 |
| Phrase-based system (Moses) | 33.3 |

<figure class="chart">
<div class="hbars" role="img" aria-label="BLEU with and without attention">
<div class="hbar"><span>Fixed vector, 30</span><span class="track"><span class="fill" style="--w: 49%"></span></span><span class="value">13.9</span></div>
<div class="hbar"><span>Attention, 30</span><span class="track"><span class="fill" style="--w: 76%"></span></span><span class="value">21.5</span></div>
<div class="hbar"><span>Fixed vector, 50</span><span class="track"><span class="fill" style="--w: 63%"></span></span><span class="value">17.8</span></div>
<div class="hbar peak"><span>Attention, 50</span><span class="track"><span class="fill" style="--w: 94%"></span></span><span class="value">26.8</span></div>
</div>
<figcaption>Even the attention model trained on short sentences beat the fixed vector model trained on longer ones</figcaption>
</figure>

On all sentences the phrase-based system was still ahead, helped by an extra monolingual corpus the neural models never saw. On sentences without unknown words, the longer trained attention model scored 36.2 against its 35.6. And unlike the fixed vector model, the one trained up to 50 words did not deteriorate with sentence length.

## The Alignments

The weights can be drawn as a grid of source words against target words. They mostly run along the diagonal, with sensible exceptions: for "European Economic Area" the French order is reversed, and the weights followed it. Treat such pictures with care as explanations, since a weight shows where the model looked and not why it chose a word, a gap that [The Limits of Explanations](/data-ai/explanation-limits) takes up.

## What Followed

Minh-Thang Luong, Hieu Pham and Christopher Manning soon compared simpler scoring functions, including a plain dot product, and attention over only a window of the source. [Attention](/data-ai/attention) walks through the arithmetic.

Here attention was an add-on to a recurrent network, which still processed words one at a time. The next question was whether the recurrence was needed at all: [How the Transformer Replaced Recurrence](/data-ai/paper-transformer).

## Key Points

- Attention keeps a vector per source word and builds a fresh weighted average for each output word
- The weights are learned with the rest of the model, with no alignment labels
- <u>Attention roughly kept its quality on long sentences, where the fixed vector model fell off</u>
- On all sentences it still trailed the phrase-based system, and without unknown words it matched it
