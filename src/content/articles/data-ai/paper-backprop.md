> In 1986 David Rumelhart, Geoffrey Hinton and Ronald Williams showed in Nature that **backpropagation** lets a network with middle layers learn what those layers should detect. The error at the output is passed backward through the network to say how each weight should change. The point of the paper was the features the hidden units invented on their own.

[How the Perceptron Learned from Examples](/data-ai/paper-perceptron) ended with a middle layer wired by chance. To do better, the app would need those units to learn what to look for in a listing photo. The trouble is that nobody can say what the right output of a middle unit is.

## The Missing Teacher

For an output unit the training data gives the desired value. A **hidden unit**, one between input and output, has no desired value. The learning procedure itself has to decide when each hidden unit should be active so that the outputs come out right. That amounts to deciding what the units should represent.

## The Procedure

Each unit adds up its weighted inputs and passes the sum through a smooth S-shaped function. The error is half the sum of squared differences between actual and desired outputs, over all examples.

<figure class="diagram">
<div class="flow">
<div class="node">Forward<br>pass</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Compare<br>to target</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Backward<br>pass</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Update<br>weights</div>
</div>
<figcaption>One sweep over the examples, repeated many times</figcaption>
</figure>

The chain rule gives how the error would change with the output units, and from that, how it would change with the layer below, and so on down. The weights then move against the slope. The paper also added **momentum**, keeping part of the previous step so that progress along a steady direction speeds up. [Backpropagation](/data-ai/backprop) works through one example by hand.

## Two Demonstrations

The first task was **mirror symmetry**: given six on or off inputs, say whether they read the same from both ends. No single input says anything about this, so a middle layer is needed. The network used two hidden units and learned it after 1,425 sweeps through all 64 inputs. Its weights came out equal and opposite around the middle, in the ratio 1 : 2 : 4.

The second used two family trees, one English and one Italian, with the same shape. Given a person and a relationship, the network had to name the other person. It trained on 100 of 104 facts and answered the remaining four correctly. Inside, some units had come to stand for generation, family branch and nationality, none of which was in the input coding.

## Our Run

We rebuilt the symmetry task with the paper's settings: 2 hidden units, step size 0.1, momentum 0.9, starting weights between −0.3 and 0.3, one update per sweep. We started it 200 times.

| Setting | Runs That Solved All 64 Inputs |
| --- | --- |
| 1,425 sweeps | 48 of 200 |
| 5,000 sweeps | 127 of 200 |
| 1,425 sweeps, no momentum (100 runs) | 0 of 100 |
| 20,000 sweeps, no momentum (100 runs) | 10 of 100 |

The solutions we inspected had the structure the paper drew. One had weights of 2.9, 5.8 and 11.6 on one side of the middle, mirrored with opposite signs on the other, which is 1 : 2 : 4.

The failures were instructive. Runs that didn't finish made exactly 8 mistakes, the number of symmetric inputs: they had settled on answering "not symmetric" every time. The paper reported that poor resting places were very rare in the authors' experience. In our version of this small task they were common, and our details may differ from theirs.

## What Was New

The chain rule trick was older. Efficient versions appeared in control engineering in the 1960s and 1970s, Linnainmaa applied it to studying sensitivity in 1976, and Paul Werbos proposed using such techniques on neural networks in 1981. Yann LeCun and David Parker found variants independently, which the paper itself acknowledges.

What this paper added was a clear demonstration that gradient descent could build useful internal representations. The authors were careful about the limits: gradient descent isn't guaranteed to find the best weights, and they did not claim this is how brains learn.

## Where It Led

The procedure is still how networks are trained, now with ReLU units, better [Optimizers and Learning Rate Schedules](/data-ai/optimizers) and care over [Initialization and Vanishing Gradients](/data-ai/initialization). Passing slopes back through many steps in time turned out to be the hard case, which leads to [How LSTM Remembers Long Sequences](/data-ai/paper-lstm).

## Key Points

- Hidden units have no target, so the procedure must work out what they should detect
- Backpropagation sends the output error backward with the chain rule to give every weight a slope
- <u>The lasting result was hidden units that learned meaningful features that nobody had specified</u>
- Our symmetry runs reproduced the 1 : 2 : 4 solution, and many runs got stuck answering the same thing
- Earlier work had the mathematics, and this paper showed what it could learn
