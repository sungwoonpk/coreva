> A **constraint satisfaction problem** asks for values of a set of variables, each from its own domain, so that every constraint holds. Because the constraints are explicit, general methods can prune choices before trying them. Choosing which variable to try next, and removing values that can no longer work, can turn a hopeless search into an instant one.

[Problems as State-Space Search](/data-ai/state-space-search) treated a state as a black box: the search could ask whether it was a goal and nothing else. Many problems let us look inside. A schedule, a timetable or a seating plan is a set of choices with rules between them, and the rules say exactly why a partial answer is doomed.

## The Parts

A CSP has **variables**, a **domain** of values for each, and **constraints** that limit which combinations are allowed. Finding any assignment that satisfies all constraints solves it.

In the textbook app, suppose sellers book one of three pickup slots, and two sellers who share a courier route must not get the same slot:

| Part | Pickup Slots |
| --- | --- |
| Variables | One per seller |
| Domain | Slot 1, 2 or 3 |
| Constraints | Sellers on a shared route get different slots |

This is graph coloring: sellers are nodes, shared routes are edges, slots are colors. CSPs are NP-hard in general, as [NP-Completeness](/algorithms/np-completeness) explains for such problems, so no method is fast on every instance. But structure helps enormously.

## Backtracking, Then Smarter

Plain **backtracking** assigns variables one at a time and undoes the last choice when a constraint breaks, as in [Backtracking](/algorithms/backtracking). It finds problems late. Three ideas find them early:

- **Forward checking.** After assigning a variable, remove the conflicting value from each unassigned neighbor. If any neighbor runs out of values, backtrack now
- **Arc consistency.** Go further: for every pair of linked variables, require that each remaining value of one has a compatible value in the other, and repeat until nothing changes. Mackworth's 1977 paper on consistency in networks of relations set out the idea of removing such inconsistencies before and during search. The well-known AC-3 algorithm takes at most about e × d³ steps, for e constraints and domains of size d
- **Ordering.** Assign the **most constrained variable** first, the one with the fewest remaining values, called MRV. Break ties by the variable with the most unassigned neighbors. When choosing a value, try the one that rules out the fewest options for neighbors

## What They Buy

We built random 3-color problems with 60 sellers and on average 4.7 shared routes each, with a solution guaranteed to exist, and counted values tried before finding one, for 20 problems. The limit was 2,000,000.

| Method | Median Values Tried | Worst | Unsolved |
| --- | --- | --- | --- |
| Plain backtracking | Over the limit | Over the limit | 18 of 20 |
| With forward checking | 180,868 | 1,358,179 | 0 |
| With most-constrained-variable ordering | 196 | 639 | 0 |
| Forward checking and that ordering | 86 | 235 | 0 |
| Arc consistency and that ordering | 63 | 139 | 0 |

The effect is not small. Plain backtracking failed on 18 of 20 problems after two million tries, and adding ordering alone solved them all in a few hundred. Arc consistency tried the fewest values, but each of its steps does more work, so on easy problems the cheaper forward checking can be faster in seconds. Measure time, not just tries.

## Local Search

A different approach starts with a complete but broken assignment and repairs it. The **min-conflicts** method picks a variable that violates a constraint and gives it the value that violates the fewest. Minton and colleagues showed that it solved the million queens problem rapidly and applied the idea to scheduling for the Hubble Space Telescope.

We placed queens one per column, using a greedy first guess, and counted repair steps over 10 runs.

| Queens | Solved | Median Repair Steps | Conflicting Queens at Start, Median |
| --- | --- | --- | --- |
| 8 | 10 of 10 | 66 | 2 |
| 100 | 10 of 10 | 50 | 6 |
| 1,000 | 10 of 10 | 62 | 10 |

The number of steps barely grew from 8 queens to 1,000. Local search is often fast on large problems with many solutions. It is incomplete: it can't prove that no solution exists, and can wander on tightly constrained instances, so restarts are common.

## Using Structure

- If the constraint graph is a **tree**, solve it in about n × d² steps by pruning from the leaves up and then assigning from the root down
- If removing a few variables leaves a tree, try each value of those few and solve the rest as a tree
- Independent parts can be solved separately

## Where This Appears

Scheduling, timetables, resource allocation, configuration of products, and puzzles such as sudoku are all CSPs. In practice, industrial solvers combine propagation, learning from failures and heuristics, and a modeling step that writes the problem well matters as much as the solver, as [Logic and Knowledge Representation](/data-ai/logic-kr) shows with satisfiability.

## Key Points

- A CSP is variables, domains and constraints, and the constraints tell why a partial answer fails
- Forward checking and arc consistency remove impossible values early
- <u>Choosing the most constrained variable first turned two million failed tries into a few hundred successful ones in our test</u>
- Min-conflicts repairs a complete assignment and scaled to 1,000 queens with about the same number of steps
- Local search is fast but can't prove that no solution exists
