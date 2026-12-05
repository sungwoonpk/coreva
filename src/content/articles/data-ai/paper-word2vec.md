> **word2vec**, from two 2013 papers by Tomas Mikolov and colleagues at Google, learns a vector for each word by training a very simple model to predict neighboring words. Stripping out the expensive parts let it train on billions of words, and the resulting vectors placed related words close together, sometimes in surprisingly regular directions.

A student searches the textbook app for "linear algebra" and the best listing says "matrix methods". To a program that treats words as separate symbols, these have nothing in common. What would help is a number list for each word, learned from text, where similar words get similar lists.

## The Idea and the Obstacle

Word vectors learned by neural language models already existed. The trouble was cost: most of the work sat in a hidden layer and in an output layer as wide as the vocabulary. So the first paper removed the hidden layer and kept two small designs.

| Design | Predicts |
| --- | --- |
| Continuous bag of words (CBOW) | The middle word from the words around it |
| Skip-gram | The words around from the middle word |

With 640 dimensions on the same data, the results on word analogy questions were:

| Model | Meaning Questions | Grammar Questions |
| --- | --- | --- |
| Recurrent network language model | 9% | 36% |
| Feedforward language model | 23% | 53% |
| CBOW | 24% | 64% |
| Skip-gram | 55% | 59% |

An analogy question asks for the word that completes a pattern, found by vector arithmetic: king minus man plus woman lands nearest queen. Only the exact word counted. The paper reported good vectors from 1.6 billion words in under a day.

## Making the Output Cheap

Predicting a word still meant scoring the whole vocabulary. The second paper offered **negative sampling**: train the model to tell the real neighbor from a few random words.

| Method | Outputs Touched per Training Pair, 100,000 Word Vocabulary |
| --- | --- |
| Full softmax | 100,000 |
| Hierarchical softmax, a tree of yes or no choices | About 17 or fewer |
| Negative sampling with 5 negatives | 6 |

Random words were drawn in proportion to their frequency raised to the power 3/4, which worked far better than the plain frequencies. The paper also dropped very frequent words like "the" at random.

## What the Tricks Bought

Skip-gram with 300 dimensions, on about one billion words of news:

| Setup | Training Time | Analogy Accuracy |
| --- | --- | --- |
| 5 negatives | 38 minutes | 59% |
| 5 negatives, frequent words dropped | 14 minutes | 60% |
| 15 negatives, frequent words dropped | 36 minutes | 61% |
| Hierarchical softmax, frequent words dropped | 21 minutes | 55% |

Dropping common words cut training time and kept or raised accuracy. The same paper treated frequent phrases such as "Air Canada" as single tokens.

## A Later Check

In 2015 Omer Levy, Yoav Goldberg and Ido Dagan compared these vectors with older methods that count word pairs. Much of the advantage came from design choices and settings, such as how negatives are smoothed, and these could be moved to the counting methods with similar gains. No method won across the board.

## What It Left Behind

The lasting idea is that a prediction task over raw text can produce reusable representations, with no labels. [Word Vectors and Their Geometry](/data-ai/word-embeddings) explores the vectors, including their biases, and [Embeddings](/data-ai/embeddings) shows the same idea for any category, such as a book or a student.

One limit stayed: each word got one vector whatever the sentence, and a bag of vectors has no word order. Reading a whole sentence and producing another is the subject of [How Seq2Seq Translates Sequences](/data-ai/paper-seq2seq).

## Key Points

- Removing the hidden layer made it possible to learn word vectors from billions of words
- Skip-gram predicts neighbors from a word, and CBOW predicts a word from its neighbors
- <u>Negative sampling replaces a choice over the whole vocabulary with telling one real neighbor from a few random words</u>
- Later work found that settings explain much of the reported advantage over counting methods
