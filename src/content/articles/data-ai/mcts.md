> **Monte Carlo Tree Search** (MCTS) chooses a move by playing many sample games from the current position and growing a search tree toward the moves that look promising. It needs only the rules of the game, no handwritten scoring function, and can be stopped at any time. A formula borrowed from bandit problems balances trying good moves again against trying less explored ones.

[Adversarial Search and Minimax](/data-ai/adversarial-search) cut the tree off at a depth and judged positions with an evaluation function. For some games nobody knows how to write a good one. MCTS replaces judgment with sampling: to find out how good a position is, play it out many times and see who tends to win.

## The Four Steps

Each iteration does four things, in the order that Browne and colleagues list in their survey.

<figure class="diagram">
<div class="flow">
<div class="node">1&nbsp;Selection: walk down the tree</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">2&nbsp;Expansion: add a new child</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node">3&nbsp;Simulation: play to the end</div>
<div class="arrow" aria-hidden="true"></div>
<div class="node hl">4&nbsp;Backpropagation: update the path</div>
</div>
<figcaption>One iteration. Thousands of them build a tree that is deep where the play looks promising</figcaption>
</figure>

After the budget runs out, play the move that was visited most. The tree is lopsided by design: good moves get far more of the effort. The method is an **anytime** algorithm, giving a better answer the longer it runs, and **aheuristic**, needing no knowledge of the game beyond its rules.

## Which Child to Walk To

Selection is a bandit problem, as in [Adaptive Experiments and Bandits](/data-ai/bandits): each child has an observed win rate and an uncertainty. Kocsis and Szepesvári applied bandit ideas to tree search in the algorithm **UCT**, and showed it is consistent, meaning the chance of picking the best move approaches one as sampling continues. The usual rule picks the child maximizing

wins / visits + C × √(ln(parent visits) / child visits).

The first term favors what has worked. The second favors what has been tried little, and grows slowly as the parent is visited. The constant C sets the balance and is chosen by experiment.

## Connect Four

We built the game on a seven-column board and played MCTS with random sample games against a simple minimax player that looks a fixed number of moves ahead with a handwritten score for lines of two and three. Scores count a win as 1 and a draw as 0.5, over 60 to 100 games each, with a random two-move opening.

| MCTS Iterations per Move | Score Against 2 Moves Ahead | Score Against 4 Moves Ahead |
| --- | --- | --- |
| 200 | 0.23 | 0.18 |
| 800 | 0.56 | 0.41 |
| 3,200 | 0.51 | 0.41 |

Going from 200 to 800 iterations more than doubled the score. Going to 3,200 did not help against these minimax players, with 60 games per cell too few to see a small change. Against itself the gain is clear:

| Match | Score of the Larger Budget |
| --- | --- |
| 200 against 50 iterations | 0.90 |
| 800 against 200 | 0.78 |
| 3,200 against 800 | 0.76 |

Random sample games have a known blind spot: they don't see that an opponent will take an immediate win, so they misjudge sharp positions. We checked whether MCTS blocks a threat that would lose at once, on random positions with exactly one such threat.

| Iterations | Threats Blocked |
| --- | --- |
| 50 | 60% |
| 200 | 95% |
| 800 | 99% |
| 3,200 | 99% |

At 50 iterations it failed to block four times in ten, which a minimax player looking two moves ahead never does. The tree eventually discovers the threat, but only after enough visits. A minimax player with a modest depth and a reasonable score function stays competitive in a game this tactical.

## The Constant C

| C | Score of 800 Iterations Against 4 Moves Ahead |
| --- | --- |
| 0.2 | 0.23 |
| 0.7 | 0.51 |
| 1.4 | 0.42 |
| 3.0 | 0.34 |

Too small a C commits early to whatever looked good in the first few games. Too large a C spreads effort evenly and learns little about any move. The best value was in between, and it depends on the game and the reward scale.

After 20,000 iterations from the empty board, the center column received 13,432 of them, two thirds of the effort, which is the opening move strong players prefer. Nothing told the program that: the win statistics did.

## Making It Stronger

- **Better sample games.** Choosing sensible moves in the playouts, such as taking a win or blocking one, removes much of the blind spot, at a cost per game
- **Learned guidance.** Replace random playouts with a network that estimates the value of a position and which moves to try. AlphaGo combined search with neural networks, as [A Short History of AI](/data-ai/ai-history) describes, and the AlphaZero paper reports reaching superhuman play in chess, shogi and Go within 24 hours starting from random play, given no domain knowledge except the rules
- **Reuse the tree** between moves
- **Parallel search**

The same idea is used outside games for planning with large branching, such as scheduling and some kinds of program and molecule search, wherever outcomes can be sampled cheaply.

## Key Points

- MCTS estimates moves by playing many sample games and grows the tree toward promising moves
- Selection balances good results and little explored moves with a bandit formula, controlled by C
- <u>Random sample games miss immediate threats at small budgets: with 50 iterations our player failed to block 40% of them</u>
- More iterations beat fewer against itself, and in our tests did not always raise the score against minimax
- Learned networks that guide the search and judge positions are what made it dominant in Go
