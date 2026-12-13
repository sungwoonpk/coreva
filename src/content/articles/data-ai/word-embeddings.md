> A **word vector** places each word at a point, learned from the words around it, so that words used in similar ways lie near one another. The geometry captures relatedness and sometimes analogies. Modern models compute vectors that depend on context, because one fixed vector can't hold two meanings.

[Embeddings](/data-ai/embeddings) introduced vectors for items. Here are the classic ones for words, and what their geometry can and can't do.

## You Shall Know a Word by Its Company

The idea is old: words that appear in similar contexts have related meanings. Two ways to turn it into vectors:

- **Prediction**: train a model to predict neighbors, as word2vec does with negative sampling
- **Counting**: build a table of how often words occur near each other and compress it. GloVe fits vectors to co-occurrence counts, and a simpler version uses positive pointwise mutual information followed by [Singular Value Decomposition](/data-ai/svd)

## Our Vectors

We built vectors by the second route from the 477 articles this site had when this page was written: 3,832 words seen at least 10 times, co-occurrence within 4 words, then SVD to 100 numbers per word. No labels and no pretrained model. The nearest neighbors by cosine similarity:

| Word | Nearest Neighbors |
| --- | --- |
| cache | invalidation, hit, lru, entry, caches |
| gradient | descent, gradients, minibatch, loss, adam |
| queue | queues, message, broker, priority, worker |
| seller | listing, book, buyer, title, id |
| latency | throughput, utilization, availability, speed, percentile |
| bayes | naive, posterior, logistic, evidence, prior |

From less than a million words, each list is sensible and reflects how this site uses the word. "Seller" is tied to our running example.

## Analogies, With Caution

Vector arithmetic "a is to b as c is to ?" computes b − a + c and finds the nearest word:

| Question | Top Answers |
| --- | --- |
| read is to reads as write is to | writes, dual, writer |
| tree is to trees as graph is to | graphs, directed, undirected |
| row is to rows as column is to | columns, values, queries |
| queue is to fifo as stack is to | recently, lru, lfu |
| encoder is to encoding as decoder is to | ordinal, category, target |

The three plural cases work. The stack question should give "lifo" and failed, and the last one wandered off into feature encoding. Famous analogy examples are real and selected: don't expect them to work generally.

## Choices That Matter

| Setting | Effect |
| --- | --- |
| Vector size | Our neighbors of "cache" were noisy with 2 numbers and clean with 100 |
| Window size | Small windows favor words that are interchangeable, large ones favor topic |
| Corpus | Vectors reflect their text: ours know systems and AI and little else |
| Rare words | Too few examples give poor vectors |

## Limits

- **One vector per word**: "bank" of a river and a money bank share it. Transformers compute a vector for each occurrence, as in [Self-Attention](/data-ai/self-attention)
- **Bias**: associations in the text, including stereotypes, are learned as geometry
- **Antonyms** appear in similar contexts and end up close
- **Compositions** of phrases are not simple sums

## Key Points

- Word vectors come from the company words keep, by predicting neighbors or compressing co-occurrence counts
- On our 477 articles, neighbors of "cache" and "queue" were sensible without any labels
- Plural analogies worked and others failed, so analogy arithmetic is unreliable
- Static vectors can't separate meanings, and models now compute context-dependent ones
- <u>Inspect neighbors before relying on vectors, and remember they reflect their corpus</u>
