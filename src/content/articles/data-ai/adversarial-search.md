> In a two-player game, the other side chooses moves to make your outcome worse. **Minimax** picks the move whose worst-case result is best, by assuming the opponent plays perfectly. **Alpha-beta pruning** gets exactly the same answer while skipping branches that can't change it. Real games are too large to search to the end, so programs stop early and estimate.

[Problems as State-Space Search](/data-ai/state-space-search) assumed the world holds still while we plan. A game doesn't: every other move is someone else's. A plan can no longer be a single path. It has to answer whatever the opponent does. This page builds that idea on tic-tac-toe, where the whole game can be searched, and then says what changes when it can't.

## Minimax

Think of the game as a tree. Positions are nodes, moves are edges, and finished games have values: +1 if X wins, −1 if O wins and 0 for a draw. X wants the largest value and O the smallest. The value of a position follows from its children:

- At X's turn, the value is the **maximum** over the moves
- At O's turn, the value is the **minimum** over the moves
- At the end of the game, the value is the result

Compute this from the leaves up and the best move is the child with the best value. For tic-tac-toe the value of the empty board is 0: with perfect play on both sides, a draw. Computing it that way visited 549,946 positions in the game tree, although only 5,478 distinct positions can come up, because many move orders reach the same position.

## Alpha-Beta Pruning

Minimax examines everything. Often it needn't. Suppose X has one move already worth a draw, and while examining a second move we find an O reply that leads to O winning. O would take that reply, so the second move is worse than the first no matter what O's other replies are. Stop looking.

**Alpha-beta pruning** keeps two bounds as it searches: the best value X can already force and the best value O can already force. When they cross, the remaining moves at that node can't affect the result, and are cut. The answer is identical to minimax.

How much it cuts depends on the order in which moves are tried.

| Move Order Tried | Positions Visited |
| --- | --- |
| Full minimax, no pruning | 549,946 |
| Worst move first | 198,837 |
| Random order, average of 30 | 14,326 |
| Board order, left to right | 18,297 |
| Center, then corners, then edges | 7,275 |
| Best move first | 2,312 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Positions visited by alpha-beta with different move orders">
<div class="hbar"><span>Minimax</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">549,946</span></div>
<div class="hbar"><span>Worst move first</span><span class="track"><span class="fill" style="--w: 36%"></span></span><span class="value">198,837</span></div>
<div class="hbar"><span>Board order</span><span class="track"><span class="fill" style="--w: 3.3%"></span></span><span class="value">18,297</span></div>
<div class="hbar"><span>Center first</span><span class="track"><span class="fill" style="--w: 1.3%"></span></span><span class="value">7,275</span></div>
<div class="hbar peak"><span>Best move first</span><span class="track"><span class="fill" style="--w: 0.4%"></span></span><span class="value">2,312</span></div>
</div>
<figcaption>All orders give the same answer, a draw</figcaption>
</figure>

With the best moves first, alpha-beta visited less than half a percent of the positions that minimax did. In general, with good ordering the cost drops from about b to the power m, for branching b and depth m, to about b to the power m/2, which means the same effort searches roughly twice as deep. Programs therefore spend effort guessing a good order, for instance trying captures first.

Remembering positions already evaluated, in a **transposition table**, removes repeat work: tic-tac-toe has 5,478 positions against hundreds of thousands of paths.

## When the Game Is Too Big

Shannon, in a 1950 paper on programming a computer to play chess, estimated about 10 to the power 120 variations from the starting position, far beyond any exhaustive search. His proposal was to look ahead a limited number of moves and then judge the position with an approximate **evaluation function**. A typical one is a weighted sum of features, such as material and mobility. The search is minimax on top of those judgments.

Stopping early gives up the guarantee of the best move. The evaluation can be wrong, and a trap just past the horizon is invisible, which is called the horizon effect.

The strength of a game program depends on how well it evaluates and how far it can search, which is why [Monte Carlo Tree Search](/data-ai/mcts) is a different answer for games where no good evaluation function is known. Deep Blue, which beat the world chess champion in 1997, combined fast special hardware, pruning and a hand-written scoring rule, as [A Short History of AI](/data-ai/ai-history) tells.

## Against a Weaker Opponent

Minimax assumes the opponent is perfect. If the opponent isn't, a safer assumption may waste chances. **Expectimax** replaces the minimum with an average over the opponent's moves, which is right when they choose at random. We played 20,000 games of each policy against a random O.

| X Policy | Wins | Draws | Losses |
| --- | --- | --- | --- |
| Random | 58.0% | 12.9% | 29.1% |
| Minimax | 96.6% | 3.4% | 0.0% |
| Expectimax | 99.6% | 0.4% | 0.0% |

Expectimax won more often, because it chooses moves that lead into positions where a random opponent is likely to err. The price is that it would be wrong against a strong opponent in general games, since it assumes mistakes that may not come. The right model of the opponent matters as much as the search. Chance events, such as dice, are handled with the same kind of averaging node.

## Key Points

- Minimax chooses the move with the best worst case by alternating maximum and minimum
- Alpha-beta pruning returns the same value while skipping branches that can't matter
- <u>Move ordering decides how much pruning saves: in tic-tac-toe, best first visited 2,312 positions and minimax 549,946</u>
- Large games need a depth limit and an evaluation function, which gives up the guarantee
- Expectimax suits an opponent who plays at random, and minimax suits one who plays well
