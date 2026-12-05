> A **deep Q-network**, from Volodymyr Mnih and colleagues at DeepMind, learned to play Atari games from screen pixels and the score alone. A first version appeared in 2013 and a larger study in Nature in 2015, where one design with one set of settings was trained separately on 49 games.

The app wants to decide when to send each student a reminder, learning from what happens afterward. There is no labeled right answer, only reward that arrives later. [Q-Learning](/data-ai/q-learning) handles this with a table of values for each situation and action. A screen of pixels has far too many situations for any table.

## The Idea and Its Danger

Replace the table with a convolutional network that takes the screen and outputs one value per action. Earlier attempts to combine reinforcement learning with such networks could be unstable, and two causes stand out. Consecutive frames are nearly identical, and the network is chasing a target that it produces itself.

## Two Remedies

<figure class="diagram">
<div class="flow">
<div class="node">Play, store each<br>step in memory</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">Learn from random<br>samples of memory</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">Targets from a copy<br>updated only now and then</div>
</div>
<figcaption>Random replay breaks up the sequence, and the frozen copy holds the target still</figcaption>
</figure>

**Experience replay** was in the 2013 paper. The separate **target network** came with the 2015 one. The main runs used 50 million frames, about 38 days of play, and kept the latest million frames in memory.

The 2015 study switched each remedy off on five games, with shorter training:

| Game | Both | Replay Only | Target Copy Only | Neither |
| --- | --- | --- | --- | --- |
| Breakout | 317 | 241 | 10 | 3 |
| Enduro | 1,006 | 831 | 142 | 29 |
| River Raid | 7,447 | 4,103 | 2,868 | 1,453 |
| Seaquest | 2,894 | 823 | 1,003 | 276 |
| Space Invaders | 1,089 | 826 | 373 | 302 |

Replay mattered most in four of the five, and both together won everywhere.

## The Evidence

In 2013, on seven games, it beat earlier methods on six and a human expert on three. In 2015, across 49 games, it beat the best earlier reinforcement learning results on 43, and reached at least 75% of a professional tester's score on 29.

That also means 20 games fell short of that mark. Games needing long chains of actions before any reward, such as Montezuma's Revenge, stayed out of reach.

## Measuring It Fairly

The game emulator is deterministic: the same actions give the same result. An agent can then score well by memorizing a sequence instead of reacting. In 2017 Marlos Machado and colleagues showed how widely evaluation methods differed between studies and proposed **sticky actions**, where the previous action sometimes repeats by chance, among other common rules.

## What Carried On

Learned value functions with replay and slowly moving targets became standard tools, as [Deep Reinforcement Learning](/data-ai/deep-rl) shows, with its own runs on how sensitive training is to the random seed.

## Where This Phase Ends

These 22 papers run from a single layer of adjustable weights to networks that see, translate, generate, follow instructions and act. The pattern repeats: a limit someone could state clearly, a change that removed it, evidence from a particular setup, and later work that narrowed the claim. Read the next paper looking for all four.

## Key Points

- A convolutional network estimated action values directly from pixels
- Experience replay and a separate target network kept training stable
- <u>One design and one set of settings learned many different games from pixels and score</u>
- It failed where rewards were rare, and later work tightened how such agents are tested
