> A **search problem** is described by a start state, the actions available, what each action does and costs, and a test for the goal. Solving it means finding a path to a goal state. Most of the art is in the description: what you put into a state decides how big the space is, and a good estimate of the remaining cost can shrink the work by a factor of dozens.

[Rational Agents and Environments](/data-ai/agents-environments) gave an agent a measure to optimize. When the world is fully observable, deterministic and has one agent, the agent can think ahead: simulate actions in its head, find a sequence that works, then carry it out. That is search.

## Describing the Problem

A courier in the app's campus pilot must visit a set of seller dorms and collect books, starting from a depot, on a grid of walkways with some blocked squares. Written as a search problem:

| Part | Courier |
| --- | --- |
| Start state | At the depot, nothing collected |
| Actions | Step north, south, east or west into a free square |
| Transition | The position changes, and arriving at a dorm marks it collected |
| Cost | One per step |
| Goal test | All dorms collected |

The key choice is the **state**. The position alone isn't enough: standing on the same square with two books collected is not the same situation as with none. The state is the position together with the set of dorms already collected. With 111 free squares on average and k dorms, there are about 111 × 2^k states.

| Dorms to Visit | States |
| --- | --- |
| 3 | 892 |
| 6 | 7,134 |
| 9 | 57,071 |

Each added dorm doubles the number. This growth is the central problem of search. Too little in the state and the solution is wrong. Too much, such as the whole path walked, and the space becomes enormous or infinite. A state should hold exactly what the future depends on.

## A Graph, Not a Tree

States and actions form a graph, and search explores it from the start. The same state can be reached by many paths, so remembering visited states avoids repeating work. Searching without that memory follows the paths as a tree, which can be far larger than the graph. The order of exploration defines the strategy:

| Strategy | Takes Next | Finds Cheapest Path? | Memory |
| --- | --- | --- | --- |
| Depth-first | The newest state | No | Small |
| Breadth-first | The oldest state | Yes, if all steps cost the same | Large |
| Uniform cost | The cheapest so far | Yes, if costs are not negative | Large |
| A* | Cheapest so far plus estimate to go | Yes, with a suitable estimate | Large |

The mechanics are in [Breadth-First Search](/algorithms/breadth-first-search), [Depth-First Search](/algorithms/depth-first-search) and [A* Search](/algorithms/a-star), which this page doesn't repeat. Here the question is what to estimate.

## Heuristics

A **heuristic** h(state) estimates the cost remaining to the goal. A* orders the frontier by g + h, the cost so far plus the estimate. If h never overestimates, which is called **admissible**, A* finds an optimal path.

The better the estimate, the fewer states it explores. A common way to find an admissible heuristic is to solve a **relaxed** version of the problem with some rules removed, as when you ignore walls and use straight grid distance.

We built four estimates for the courier and counted states expanded, averaged over 15 random campuses.

| Estimate of Remaining Steps | 3 Dorms | 6 Dorms | 9 Dorms |
| --- | --- | --- | --- |
| None, which is uniform cost search | 370 | 3,208 | 28,544 |
| Number of dorms left | 291 | 2,199 | 16,994 |
| Distance to the farthest dorm left | 108 | 842 | 6,471 |
| Distance to the nearest plus a spanning tree of those left | 53 | 169 | 435 |

<figure class="chart">
<div class="hbars" role="img" aria-label="States expanded for nine dorms by heuristic">
<div class="hbar"><span>No estimate</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">28,544</span></div>
<div class="hbar"><span>Dorms left</span><span class="track"><span class="fill" style="--w: 60%"></span></span><span class="value">16,994</span></div>
<div class="hbar"><span>Farthest dorm</span><span class="track"><span class="fill" style="--w: 23%"></span></span><span class="value">6,471</span></div>
<div class="hbar peak"><span>Spanning tree</span><span class="track"><span class="fill" style="--w: 1.5%"></span></span><span class="value">435</span></div>
</div>
<figcaption>States expanded for nine dorms. All four estimates found paths of the same length</figcaption>
</figure>

With nine dorms, the best estimate explores 65 times fewer states than no estimate. All four found the same cheapest cost on every campus, as admissibility promises. The spanning tree works because the courier has to connect all remaining dorms somehow, and the cheapest way to connect them without any ordering is a spanning tree, which can't cost more than visiting them.

The estimate has a cost too. The spanning tree takes more computation per state than counting dorms, so the saving in states must outweigh it. Here it clearly does.

## When the Space Is Too Large

- **Depth limits and iterative deepening** repeat depth-first search with a growing limit, getting breadth-first's guarantee with small memory
- **Greedy and weighted search** trade optimality for speed by trusting the estimate more
- **Local search** keeps only the current solution and improves it, as in [Constraint Satisfaction](/data-ai/csp)
- **Decomposition** splits the problem into independent parts, or finds repeated subproblems, as in dynamic programming

For the courier with 30 dorms the state count is about 111 × 2^30, around a hundred billion, and exact search is out. Then you accept a good route rather than the best one.

## Key Points

- A search problem is a start state, actions, transitions, costs and a goal test
- The state must contain exactly what the future depends on, and each extra yes-or-no fact doubles the space
- <u>A better heuristic that never overestimates keeps the answer optimal and can cut the states explored by a large factor</u>
- In our courier test a spanning tree estimate explored 435 states where no estimate explored 28,544
- When the space is too large, trade optimality for speed
