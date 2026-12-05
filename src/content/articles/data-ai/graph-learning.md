> A **graph neural network** learns from things and the links between them. Each layer lets every node collect information from its neighbors and combine it with its own, so after a few layers a node's description reflects its surroundings. This helps when linked nodes tend to be alike. It stops helping, and starts hurting, when layers pile up or links carry no information.

Much data is a network: students who share courses, books bought together, pages that link, atoms in a molecule. The models in this book so far take each row on its own. A graph says that rows are connected, and the connections often carry what the features lack. This page shows how to use them.

## Message Passing

A graph has **nodes**, each with a feature vector, and **edges** between them. A layer of a graph network does three things for every node:

1. Gather the vectors of its neighbors, the **messages**
2. **Aggregate** them with an order-independent operation, such as a sum or mean
3. **Update** the node's vector from the aggregate and its own previous vector, through learned weights

Gilmer and colleagues showed that several earlier models fit this framework, which they called message passing neural networks. Because aggregation ignores order, the result doesn't depend on how the neighbors are listed, a property a graph model must have since a graph has no natural order.

## Graph Convolutions and Cousins

- **GCN**, by Kipf and Welling, averages neighbor vectors, including the node itself, with weights based on node degrees, then applies a linear map and a nonlinearity. They motivated it from a first-order approximation of spectral graph convolutions and used it for semi-supervised learning, where a few nodes are labeled
- **GraphSAGE** samples a fixed number of neighbors and learns the aggregation, so it can handle nodes that weren't there during training
- **Graph attention networks** let each node weigh its neighbors differently, learning which ones matter

## What the Graph Adds

We built a graph of 900 students in three programs. Students in the same program are more often linked, on average about 12 links each. Each student also has 16 weakly informative features. Only 10 students per program are labeled. We compared methods over five random graphs.

| Method | Accuracy on Unlabeled Students |
| --- | --- |
| Logistic regression on features only | 48.7% |
| Network on features only, no edges | 48.8% |
| Label propagation on the graph only | 87.9% |
| GCN with 1 layer | 80.5% |
| GCN with 2 layers | 96.1% |
| GCN with 3 layers | 98.6% |
| GCN with 4 layers | 99.1% |

Features alone are barely better than guessing among three programs. The graph alone does much better. Combining both with two or more layers does best, because each node gets a denoised version of its neighbors' features. With only 2 labeled students per program, the two-layer network still reached 91.7%, while features alone scored 42.9%.

## Too Many Layers

More layers did not keep helping.

| Layers | GCN Accuracy |
| --- | --- |
| 6 | 97.4% |
| 8 | 94.7% |
| 12 | 32.6% |
| 16 | 34.6% |

Li, Han and Wu showed that graph convolution is a form of Laplacian smoothing, which mixes each node's features with its neighbors'. That is why it works, and why a deep GCN can make node features indistinguishable, called **over-smoothing**. To see it alone, we averaged the features over neighbors k times with no learned weights between, then classified.

| Averaging Steps k | Accuracy | Average Similarity Between Any Two Nodes |
| --- | --- | --- |
| 0 | 47.4% | 0.21 |
| 2 | 95.5% | 0.43 |
| 5 | 98.4% | 0.85 |
| 10 | 97.3% | 0.99 |
| 20 | 58.1% | 1.00 |
| 40 | 32.7% | 1.00 |

By 40 steps every node looks the same and accuracy is at chance. Most graph networks therefore use two or three layers. Residual links, normalization and keeping early representations help deeper ones, as [Residual Networks](/data-ai/residual-networks) did for images.

## When the Graph Doesn't Help

We made a graph where links ignore the program, with the same number of links. Features alone scored 46.2%, and the two-layer GCN scored 37.1%, **worse**. Averaging with random neighbors destroys the little signal there is. Before using a graph network, check that linked nodes really are more alike than random ones, which is called **homophily**. Some graphs connect unlike things, such as buyers and sellers, and need methods designed for that.

## Limits and Practice

- Xu and colleagues showed that message passing networks of the common kind are at most as powerful as the Weisfeiler-Lehman graph isomorphism test, so they can't tell some different graphs apart
- Predictions can be about a node, an edge, such as whether two students will exchange a book, or a whole graph, using a **pooling** step
- Large graphs need neighbor sampling, since a few layers can reach most of the graph
- Split carefully: test nodes linked to training nodes leak information, as in [Data Leakage](/data-ai/data-leakage)
- Compare with label propagation and with features alone before adding complexity

## Key Points

- A graph layer gathers, aggregates and updates, so a node's description reflects its neighbors
- With informative links and few labels, our graph network reached 96% where features alone reached 49%
- <u>Too many layers over-smooth until all nodes look alike, and accuracy fell to chance by 12 layers</u>
- If links don't connect similar nodes, the graph can make results worse
- Check homophily, compare with simple baselines, and split with leakage in mind
