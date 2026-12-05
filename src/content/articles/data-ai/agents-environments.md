> An **agent** is anything that perceives its environment through sensors and acts on it through actuators. A **rational** agent picks the action expected to do best by a stated performance measure, given what it has perceived so far. Classical AI starts here: describe the task environment precisely, then choose an agent design that suits it.

The earlier parts of this book mostly built models that answer a question: what price, how likely a scam. This part asks a different one: what should a program do, step after step? That is the oldest framing of the field. The authors of the standard textbook describe AI as the study of agents that receive percepts from the environment and perform actions.

## The Task: Collecting Returned Books

Suppose the campus has a wall of 16 lockers, a four by four grid, where borrowers drop returned books. A small robot moves along them, one step at a time, and collects books. New books appear at random. We will use this task to compare agent designs, because it is small enough to run and rich enough to show the differences.

## Describing the Environment With PEAS

A common way to write down a task is **PEAS**: Performance measure, Environment, Actuators and Sensors. Writing it first settles what "doing well" means before any code.

| Part | Locker Robot |
| --- | --- |
| Performance measure | Ten points per book collected, minus one per move |
| Environment | A 4 by 4 grid of lockers, books appearing at random |
| Actuators | Move up, down, left or right, collect |
| Sensors | Whether this locker has a book, and in one design, which lockers do |

The performance measure matters most. Reward only collecting, and a robot that races around forever scores well. Penalize every move, and a robot that never moves scores zero without loss, and can be rational under that measure. Rationality is defined against the measure we write, so a badly written measure produces a badly behaved agent that is perfectly rational.

## Properties of Environments

| Property | The Question | Locker Robot |
| --- | --- | --- |
| Fully or partially observable | Can the agent see the whole state? | Partially, unless it has a camera on all lockers |
| Deterministic or stochastic | Does the action fully determine the next state? | Moves are deterministic, new books are random |
| Single or multi-agent | Do others act with their own goals? | Single |
| Static or dynamic | Does the world change while the agent decides? | Dynamic, books keep appearing |
| Known or unknown | Does the agent know how the world works? | We assume it knows how moves work |

The properties decide which methods apply. A fully observable, deterministic, single-agent world calls for search, as in [Problems as State-Space Search](/data-ai/state-space-search). Opponents call for game search, as in [Adversarial Search and Minimax](/data-ai/adversarial-search). Uncertainty calls for probability, as in [Hidden Markov Models](/data-ai/hmms).

## Agent Designs

- **Reflex agent.** Acts on the current percept only: if there is a book here, collect it, otherwise move. A random move keeps it from getting stuck
- **Model-based agent.** Keeps an internal record of what it has seen, here which lockers it visited and when, and acts on that
- **Goal-based agent.** Has something it is trying to achieve and plans how to reach it, such as walking to the nearest known book
- **Utility-based agent.** Weighs several outcomes by how good they are, such as collecting books sooner versus moving less
- **Learning agent.** Improves its behavior from experience, as in [Markov Decision Processes](/data-ai/mdps)

## Four Designs on the Same Task

We ran four designs for 400 steps each, on 300 random runs. A random agent wanders. A patrol agent sweeps the grid in a fixed order. A memory agent heads for the locker it has not visited for longest. A seeing agent has a camera that shows which lockers hold books and walks to the nearest one.

| Design | Books Collected | Moves | Average Steps a Book Waited | Score |
| --- | --- | --- | --- | --- |
| Random | 59.7 | 256 | 29.8 | 341 |
| Patrol in a fixed order | 78.3 | 322 | 12.4 | 462 |
| Memory of visits | 81.7 | 318 | 9.7 | 499 |
| Sees all lockers | 88.8 | 197 | 4.6 | 691 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Score of four agent designs on the locker task">
<div class="hbar"><span>Random</span><span class="track"><span class="fill" style="--w: 49%"></span></span><span class="value">341</span></div>
<div class="hbar"><span>Patrol</span><span class="track"><span class="fill" style="--w: 67%"></span></span><span class="value">462</span></div>
<div class="hbar"><span>Memory</span><span class="track"><span class="fill" style="--w: 72%"></span></span><span class="value">499</span></div>
<div class="hbar peak"><span>Sees all lockers</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">691</span></div>
</div>
<figcaption>Score is ten points per book minus one per move, averaged over 300 runs</figcaption>
</figure>

Two lessons stand out. A fixed patrol gets most of the way without any intelligence, which is a baseline worth beating, as in [Baselines and Heuristics](/data-ai/baselines). Remembering what was visited adds a little. Better sensing adds the most: the seeing agent collects more books, moves 40% less and halves the wait. Money spent on a camera may be worth more than money spent on a cleverer decision rule.

## Rational Is Not Omniscient

A rational agent does the best it can with what it has perceived, not what actually happens. If a book appears behind the robot just after it leaves, that isn't a failure of rationality. Looking, which improves later decisions, is itself an action that a rational agent should choose when it is worth its cost.

## Key Points

- An agent perceives and acts, and a rational one chooses the action expected to do best by a stated measure
- Write the task as performance measure, environment, actuators and sensors before designing anything
- <u>Rationality is relative to the performance measure, so a badly written measure produces a badly behaved rational agent</u>
- The environment's properties, such as observability and randomness, decide which methods fit
- In our locker task better sensing helped more than a cleverer rule
