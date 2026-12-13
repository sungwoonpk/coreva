> A **bag of words** represents a text by how often each word appears, ignoring order. **TF-IDF** weighs those counts so that words found everywhere count little and words that are rare across the collection count a lot. The result is a simple, fast and still useful baseline for search and classification.

A model needs numbers, and a text is a string. The oldest answer is to count words.

## Counting

Build a vocabulary of all words. Each document becomes a long vector with one position per word, holding its count. Most positions are zero, so the vector is **sparse**. The order is thrown away: "the buyer cheated the seller" and "the seller cheated the buyer" have identical bags.

We tried this on a real collection: the 477 articles this site had when this page was written, with 675,596 words and 12,547 distinct words or punctuation marks.

## Not All Words Are Equal

In the article on attention, the five most frequent items were "the" 50 times, the period, the comma, "a" and "and". None says what the article is about.

**Inverse document frequency** measures how rare a word is across documents: idf(w) = ln(number of documents / number of documents containing w). TF-IDF multiplies the count in a document by it.

| Word | Documents Containing It, of 477 | IDF |
| --- | --- | --- |
| the | 477 | 0 |
| data | 336 | 0.35 |
| model | 202 | 0.86 |
| cache | 94 | 1.62 |
| gradient | 38 | 2.53 |
| paxos | 9 | 3.97 |

A word in every document gets weight 0. For the attention article, the top words by TF-IDF were attention, decoder, encoder, alignment, output, weights, reversal and soft: a fair summary, from counting alone.

## Using the Vectors

Compare two documents with **cosine similarity**, from [Norms, Distances and Similarity](/data-ai/norms-distances). We asked two things: can a document's subject be predicted from 20 percent labeled examples, and is a document's nearest neighbor from the same subject?

| Representation | Subject Classification | Nearest Neighbor Same Subject |
| --- | --- | --- |
| Raw counts | 91.6% | 88.7% |
| TF-IDF | 95.8% | 96.2% |
| Word present or not | 99.0% | 98.1% |

The nearest neighbor of the attention article was, with raw counts, an article about caching and model routing, with a similarity of 0.88 that mostly reflects shared common words. With TF-IDF it was the encoder-decoder article, at 0.51.

Presence alone did best on this subject task, since which words appear says more about the topic than how often. TF-IDF is not automatically the best weighting, so try simple options and measure.

## What Is Lost

- **Order and grammar**: negation and who did what to whom disappear. Adding **n-grams**, pairs and triples of words, recovers a little at the price of a much bigger vocabulary
- **Meaning**: "car" and "automobile" are unrelated columns, which [Word Vectors and Their Geometry](/data-ai/word-embeddings) addresses
- **New words** have no column
- **Length**: long documents have bigger counts, so normalize

## Where It Still Wins

Search engines start from word-matching scores such as BM25, a refinement of TF-IDF with saturation and length correction. [Naive Bayes](/data-ai/naive-bayes) and logistic regression on bags of words are strong, cheap baselines for spam and topic tasks. Try them before a language model.

## Key Points

- A bag of words counts words and ignores order
- IDF down-weights words found everywhere: "the" got 0 and "paxos" 3.97 on our articles
- TF-IDF found the encoder-decoder article as the nearest neighbor of the attention one, where raw counts did not
- Meaning, order and unseen words are lost
- <u>Use it as the baseline any text model has to beat</u>
