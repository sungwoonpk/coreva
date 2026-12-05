> **Long short-term memory**, published by Sepp Hochreiter and Jürgen Schmidhuber in Neural Computation in 1997, is a recurrent network built so that the error signal can travel back across very many steps without fading. A cell holds its content unchanged, and learned gates decide when to write to it and when to read it.

A student scrolls through the textbook app, opens a calculus book, browses for a long time, then buys. To learn that the first tap mattered, a network reading the session one event at a time has to carry that fact, and the correction for it, across the whole gap.

## The Problem

[How Backpropagation Trains Networks](/data-ai/paper-backprop) passes error backward layer by layer. In a recurrent network the layers are time steps, and the same weights repeat. Hochreiter had analyzed this in 1991: the signal tends to blow up or vanish, exponentially in the number of steps.

A single number shows why. Multiply by the same factor once per step:

| Factor per Step | After 10 Steps | After 100 Steps | After 1,000 Steps |
| --- | --- | --- | --- |
| 0.9 | 0.35 | 0.000027 | 1.8 × 10⁻⁴⁶ |
| 1.0 | 1 | 1 | 1 |
| 1.1 | 2.6 | 14,000 | 2.5 × 10⁴¹ |

Only a factor of exactly 1 survives a long gap.

## The Fix

So the paper built a unit with a connection to itself of weight 1 and no squashing function, which it called the **constant error carousel**. Whatever goes in stays, and error inside it flows back unchanged.

A bare unit like that has two conflicts. The same input weight must sometimes store a signal and sometimes ignore it, and the same output weight must sometimes reveal the content and sometimes hide it. The answer was to add gates that depend on context.

<figure class="diagram">
<div class="flow">
<div class="node">Input gate<br>when to write</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Memory cell<br>self-connection of 1</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Output gate<br>when to read</div>
</div>
<figcaption>The 1997 cell had these two gates and no way to erase itself</figcaption>
</figure>

The method also cut off some gradient paths on purpose, which kept the cost per step and weight constant while leaving the carousel's error flow intact.

## What the Paper Showed

The tests were artificial tasks designed to require long memory. In the **adding problem**, a long stream of numbers has two of them marked, and at the end the network must report their sum.

| Sequence Length | Shortest Gap to Bridge | Training Sequences Needed | Wrong out of 2,560 Test Sequences |
| --- | --- | --- | --- |
| 100 | 50 | 74,000 | 1 |
| 500 | 250 | 209,000 | 0 |
| 1,000 | 500 | 853,000 | 1 |

Other experiments reported bridging gaps of more than 1,000 steps, on tasks that the earlier recurrent methods compared in the paper could not solve. The authors also noted that many easier benchmarks of the time fell to random guessing of weights, so they chose tasks where guessing would fail.

## What It Left Open

The paper listed its own limits. With the shortened gradient, tasks such as the exclusive or of two widely separated inputs were hard, because getting one input right brings no gain until both are right.

A second gap showed up later. A cell that only accumulates can't reset when one story ends and another begins. Felix Gers, Schmidhuber and Fred Cummins added the **forget gate** within a few years. A large later comparison of eight variants across three tasks found the forget gate and the output activation function to be the most critical parts, and no variant clearly better than the standard one.

## From Then to Now

The LSTM in current libraries is the version with the forget gate, shown in [Long Short-Term Memory and GRUs](/data-ai/lstm-gru), including a run where the starting value of that gate decided whether our network could remember at all.

The idea of a path that carries information forward unchanged, with learned changes added to it, appears again in [How ResNet Trains Very Deep Networks](/data-ai/paper-resnet). First, though, deep networks had to prove themselves on real images.

## Key Points

- Error passed back through many time steps tends to vanish or explode
- A cell with a self-connection of 1 keeps both its content and the error flowing through it
- <u>Gates learn when to write and read, so keeping information became the default and changing it a decision</u>
- The original cell had no forget gate, which was added a few years later
