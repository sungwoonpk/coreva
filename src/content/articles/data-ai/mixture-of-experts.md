> A **mixture of experts** replaces one large feed-forward layer with several smaller ones and a **router** that sends each token to a few of them. The model holds many more parameters than it uses for any one token. Balancing the experts and serving them efficiently are the main difficulties.

More parameters usually help, and more computation per token costs money. A mixture of experts tries to have the first without the second.

## The Layer

The router, a small network, scores the experts for each token and picks the top one or two. Only those run. The output is their weighted result. Shazeer and colleagues introduced sparsely gated layers of this kind, and Fedus, Zoph and Shazeer's Switch Transformer simplified routing to **one** expert per token and scaled to a trillion parameters.

<figure class="diagram">
<div class="flow">
<div class="node">Token</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Router picks experts</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Only chosen experts compute</div>
</div>
<figcaption>Parameters grow with the number of experts, while work per token stays fixed</figcaption>
</figure>

## A Toy Test

We built a task made of eight clusters of inputs, each needing a different simple function, and compared models with 8 small experts and single-expert routing:

| Model | Parameters | Test Error, Three Seeds | Expert Shares of Tokens, One Seed |
| --- | --- | --- | --- |
| Dense, same work per token | 80 | 0.46, 0.57, 0.38 | |
| Dense, all the parameters | 640 | 0.010, 0.013, 0.012 | |
| Experts, no balancing | 704 | 0.002, 0.001, 0.001 | 25, 25, 24, 13, 13, 0, 0, 0 percent |
| Experts, with balancing | 704 | 0.015, 0.004, 0.062 | 13, 13, 13, 13, 12, 12, 12, 12 percent |

The variance of the targets was 1.83. The mixture beat the small dense model by far, and even the large dense one, while doing the work of the small one per token. 

Without a balancing term, three of the eight experts were never chosen. With it, all were used evenly, and one seed did worse. At this toy scale, unused experts cost nothing. In large systems, they waste memory and overload the devices holding the popular ones.

## Balancing

Switch Transformers add an auxiliary loss that pushes the router to spread tokens evenly, and sets a **capacity**: how many tokens an expert takes before the rest are dropped or passed on. The aim is predictable hardware use, which is also why strict balance can cost some accuracy.

## Trade-Offs

| Gain | Cost |
| --- | --- |
| More parameters for the same computation | More memory to hold them |
| Specialization | Routing can be unstable and hard to debug |
| Faster than an equally large dense model | Communication between devices holding experts |
| | Serving small batches is less efficient |

## When It Makes Sense

Large models where inference compute is the limit and memory is available. For small models, a dense layer is simpler.

## Key Points

- A mixture of experts routes each token to a few of many sub-networks
- The parameter count grows while computation per token stays fixed
- Our eight experts beat a dense model of equal per-token work by a wide margin
- Without balancing, three of eight experts were unused, and forced balance sometimes hurt accuracy
- <u>Use experts when compute per token is the limit and memory isn't</u>
