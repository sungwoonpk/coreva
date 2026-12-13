> A **tokenizer** splits text into the units a language model reads. Words are too many and keep appearing, and characters make sequences very long. **Subword** methods such as byte pair encoding learn frequent pieces, so common words are one token and rare words are several, and nothing is ever unknown.

Everything a language model does happens on tokens. Their choice affects the vocabulary size, the length of every text and what the model can even see.

## The Problem With Words

We split 80 percent of the site's articles at the time of writing into words and tested on the rest. Of 113,002 test words, 1.30 percent had never appeared in training, 841 distinct ones. A word-level model has no way to handle them except an "unknown" token.

## Byte Pair Encoding

Byte pair encoding began as a compression method, and was adapted for translation:

1. Start with each word as a string of characters plus an end-of-word mark
2. Count all adjacent pairs of symbols
3. Merge the most frequent pair into a new symbol
4. Repeat for as many merges as the vocabulary allows

On our training text, the first merges were: "e" with the word end (87,405 times), then "s" with the end, "t" with "h", and so on to "the". Merging stops at a chosen number.

## Vocabulary Against Length

| Merges | Vocabulary Size | Average Tokens per Test Word |
| --- | --- | --- |
| 0, characters | 27 | 5.47 |
| 100 | 127 | 2.91 |
| 500 | 527 | 1.97 |
| 1,000 | 1,027 | 1.63 |
| 3,000 | 3,027 | 1.21 |

A bigger vocabulary makes texts shorter, so a model sees more words in its window and spends less computation per text, at the cost of a bigger output layer. Real models use vocabularies in the tens to hundreds of thousands.

## What It Looks Like

With 1,000 merges, shown with spaces between tokens:

| Word | Tokens |
| --- | --- |
| the | the |
| tokenization | tok en iz ation |
| overfitting | over f it ting |
| backpropagation | back pro p ag ation |
| unbelievably, never seen in training | un be li ev ab ly |
| zyzzyva, never seen | z y z z y v a |

Unseen words still tokenize, since in the worst case they fall back to characters.

## Variants

- **Byte-level** BPE starts from the 256 possible bytes, so any text in any script can be encoded. An emoji is 4 bytes and a Korean syllable 3, which means non-Latin text often takes more tokens, and costs more, than English
- **WordPiece** chooses merges by likelihood rather than raw count, used by BERT
- **SentencePiece** trains directly on raw text, including spaces, which suits languages written without spaces between words
- **Special tokens** mark the start, end and roles in a conversation

## Effects You Will Meet

- Models struggle with character-level tasks, like counting letters or reversing a word, because they see pieces and not letters
- Arithmetic depends on how numbers are split
- Prices and context limits are counted in tokens, not words
- The tokenizer is **fixed with the model**: mismatching tokenizers give nonsense
- Whitespace and capitalization change tokens

[Autoregressive and Masked Pretraining](/data-ai/pretraining-objectives) shows what the model does with the tokens.

## Key Points

- Subword tokenizers learn frequent pieces and never produce unknown words
- BPE repeatedly merges the most frequent adjacent pair
- On our text, 0 merges gave 5.47 tokens per word and 3,000 merges 1.21
- Byte-level tokenizers handle any script, and non-English text often costs more tokens
- <u>Count length and cost in tokens, and always use the model's own tokenizer</u>
