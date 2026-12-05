> Frank Rosenblatt's **perceptron**, described in Psychological Review in 1958, was a model that learned by changing the strength of connections. Sensor signals passed through randomly wired units to a response, and reinforcement shifted which response won. It showed that a machine could learn to tell patterns apart from examples, and also where one that learns in one place stops.

The textbook app wants to know whether a photographed spine stands upright or lies flat. Writing rules for every position is hopeless, so we would like to show examples and let the program work it out. In 1958 that was a new thing to ask of a machine.

## The Question

Rosenblatt, a psychologist at the Cornell Aeronautical Laboratory, opened with three questions: how is information about the world sensed, in what form is it stored, and how does the stored part change behavior? One camp held that a brain keeps coded pictures and compares them with new input.

Rosenblatt took the other side: what is learned lives in the connections themselves. Because the wiring of a real nervous system is unknown and partly random, the paper analyzed the model with probability theory instead of logic circuits.

## The Machine

<figure class="diagram">
<div class="flow">
<div class="node">Sensory points<br>the retina</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Association units<br>random wiring, threshold</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Response units<br>compete</div>
</div>
<figcaption>Learning changes how much the active association units count toward each response</figcaption>
</figure>

An **association unit** receives some excitatory and some inhibitory links from random sensory points, and fires if the total reaches its threshold. Each response draws on many of these units. When a response is reinforced, the units that were active gain weight, so a similar stimulus is more likely to produce that response again.

## What the Paper Concluded

The analysis, supported by simulations on an IBM 704 computer, separates two kinds of worlds.

| World | What the Perceptron Could Do |
| --- | --- |
| Unrelated random stimuli | Learn specific pairs better than chance, fading toward chance as more are learned, with no generalization |
| Classes of similar stimuli | Hold a level above chance as more are learned, closer to perfect with more association units, and classify unseen examples |

The paper also observed that the memory is spread out, so removing part of the association system lowers performance generally and doesn't erase one particular memory. And it named a limit: judging relations, such as naming the object to the left of a square, was excessively difficult for this design.

A university account of the work records the demonstration that made it famous. In July 1958, after 50 trials, an IBM 704 told cards marked on the left from cards marked on the right.

## The Rule Taught Today

The version most courses teach is simpler than the 1958 model. Keep a weight for each input to the output, and when an example is classified wrongly, add the input to the weights or subtract it, toward the right answer. This **error correction** rule became known through the perceptron convergence procedure, and [Linear Classifiers](/data-ai/linear-classifiers) shows it in action.

## Our Run

We built a small version: a 20 by 20 retina, a bar of 3 by 12 cells at a random position, lying flat or standing, with 2% of cells flipped. Each association unit had 5 excitatory and 3 inhibitory links and a threshold of 2, wired at random and never changed. We learned only the output weights, with the error correction rule, on 1,000 examples, and tested on 2,000. Figures are means over five wirings.

| What Feeds the Output | Test Accuracy |
| --- | --- |
| Raw pixels | 56.1% |
| 10 association units | 46.6% |
| 50 association units | 65.2% |
| 200 association units | 88.2% |
| 1,000 association units | 98.8% |
| 4,000 association units | 99.9% |

<figure class="chart">
<div class="hbars" role="img" aria-label="Accuracy by number of association units">
<div class="hbar"><span>Raw pixels</span><span class="track"><span class="fill" style="--w: 56%"></span></span><span class="value">56.1%</span></div>
<div class="hbar"><span>50 units</span><span class="track"><span class="fill" style="--w: 65%"></span></span><span class="value">65.2%</span></div>
<div class="hbar"><span>200 units</span><span class="track"><span class="fill" style="--w: 88%"></span></span><span class="value">88.2%</span></div>
<div class="hbar peak"><span>4,000 units</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">99.9%</span></div>
</div>
<figcaption>Random features that never learn still help, if there are enough of them</figcaption>
</figure>

Raw pixels are near chance, because a bar can be anywhere and no single cell says which way it lies. A random unit that happens to look along a line carries a little evidence, and thousands of them carry enough. With only 10, there was less to work with than in the pixels. This matches the paper's point that more association units raise the level reached.

## What Came Next

The middle layer here was chosen by chance and stayed that way. Learning happened only at the last step, and a single layer of weights can't compute some simple functions, such as exclusive or. In 1969 Marvin Minsky and Seymour Papert's book Perceptrons laid out limits of this family, and interest and funding fell away.

The missing piece was a way to teach the middle units what to detect. That is the subject of [How Backpropagation Trains Networks](/data-ai/paper-backprop), and the modern networks built on it are described in [From Linear Models to Multilayer Networks](/data-ai/perceptron-mlp).

## Key Points

- The 1958 perceptron stored learning in connection strengths, analyzed with probability
- It had random, fixed association units and learned which of them should count
- <u>In our run, fixed random units went from worse than raw pixels at 10 units to 99.9% at 4,000</u>
- The familiar error correction rule is a later and simpler form
- Its limit was that the middle layer did not learn
