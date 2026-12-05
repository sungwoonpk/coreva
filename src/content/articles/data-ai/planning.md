> **Automated planning** finds a sequence of actions that turns a starting situation into one that satisfies a goal, using a general description of the actions. The classic format lists, for each action, what must be true before it, what it makes true and what it makes false. Because that description is general, a single planner can solve many different problems, and good estimates can be derived from the description itself.

[Problems as State-Space Search](/data-ai/state-space-search) needed us to write the successor function and the heuristic for each problem. [Logic and Knowledge Representation](/data-ai/logic-kr) showed how to state facts. Planning joins them: describe the actions as facts and rules, and let a general program do the search.

## Describing Actions

The **STRIPS** system of Fikes and Nilsson, from 1971, represented a world as a set of facts and each operator by what had to hold, plus a list of facts to add and a list to delete. The Planning Domain Definition Language, PDDL, introduced by McDermott in 1998, later standardized that style. An action to move a book from one shelf to the top of another looks like this in plain terms:

| Part | Action: Stack Book x on Book y |
| --- | --- |
| Preconditions | The robot holds x, and y has nothing on it |
| Adds | x is on y, x has nothing on it, the robot's hand is free |
| Deletes | The robot holds x, y has nothing on it |

A **state** is the set of facts that are true. An action applies when its preconditions are in the state, and the result is the state minus the deletes plus the adds. A **plan** is a sequence of actions after which the goal facts hold. Facts not changed by an action stay as they were, which settles the awkward question of what doesn't change.

## Why It Is Hard

The number of states grows explosively with the number of objects, and deciding whether a plan exists is PSPACE-complete even in its simplest form, as the planning literature notes, citing Bylander. That is believed to be harder than NP. Yet practical planners solve large problems, because most real problems have structure that an estimate can exploit.

## Heuristics From the Description

The trick is to derive an estimate automatically. Solve a **relaxed** problem where actions never delete anything. Facts then only accumulate, which is much easier to reason about. The FF planner of Hoffmann and Nebel uses forward search with an estimate of goal distance obtained by ignoring delete lists, and it was the most successful automatic planner at the AIPS-2000 competition, according to its authors.

We built a small planner for the classic blocks world, stacking books into target towers, and compared four search strategies on eight random problems at each size.

| Strategy | 4 Books | 5 Books | 6 Books | 7 Books |
| --- | --- | --- | --- | --- |
| Blind breadth-first, states expanded | 88 | 390 | 3,222 | 23,146 |
| A* counting unmet goals | 25 | 104 | 440 | 2,078 |
| A* with the maximum relaxed cost | 22 | 100 | 536 | 3,134 |
| Greedy search with the summed relaxed cost | 8 | 11 | 24 | 32 |

| Median Plan Length | 4 Books | 5 Books | 6 Books | 7 Books |
| --- | --- | --- | --- | --- |
| Breadth-first and both A* | 6 | 9 | 12 | 14 |
| Greedy | 6 | 9 | 15 | 17 |

<figure class="chart">
<div class="hbars" role="img" aria-label="States expanded for seven books by strategy">
<div class="hbar"><span>Blind</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">23,146</span></div>
<div class="hbar"><span>A* unmet goals</span><span class="track"><span class="fill" style="--w: 9%"></span></span><span class="value">2,078</span></div>
<div class="hbar"><span>A* relaxed maximum</span><span class="track"><span class="fill" style="--w: 14%"></span></span><span class="value">3,134</span></div>
<div class="hbar peak"><span>Greedy relaxed sum</span><span class="track"><span class="fill" style="--w: 0.2%"></span></span><span class="value">32</span></div>
</div>
<figcaption>States expanded to plan with seven books</figcaption>
</figure>

Three things stand out.

**Estimates matter most as problems grow.** Counting unmet goals cut the states expanded about 3.5 times with four books and about 11 times with seven.

**A better heuristic is not always a faster one.** The relaxed maximum expanded more states than counting unmet goals on six and seven books, and took much longer per state to compute. In our code, the eight seven-book problems took 16.7 seconds in total with it and 0.2 seconds with the simple count, since computing the relaxed problem is expensive in Python.

**Greedy search is far faster and gives longer plans.** It expanded 32 states against 23,146 and returned plans of 17 steps where 14 was possible. For many applications, such as a warehouse robot that replans often, a good plan soon is worth more than the best plan later.

## Beyond the Basics

- **Fast Downward** translates the problem into variables with several values and uses the structure of their dependencies, a causal graph heuristic
- **Backward search** starts from the goal and works back to facts that already hold
- **Hierarchical planning** breaks tasks into subtasks using knowledge of how things are usually done
- **Uncertainty** is handled by planning over probabilities, as in [Markov Decision Processes](/data-ai/mdps), which assumes outcomes are random but the state is visible
- **Language models** can propose plans, and a classical planner or checker can verify them

## Where It Appears

Logistics, spacecraft and robot operations, workflow composition, game characters and the control of complex machines. The practical limit is often the model of the world: a planner is only as right as the preconditions and effects it was given, and the real world has actions that fail. A plan should be monitored and replanned, as [Rational Agents and Environments](/data-ai/agents-environments) would put it for a stochastic environment.

## Key Points

- Planning describes actions by preconditions, additions and deletions, and searches for a sequence that reaches the goal
- Deciding whether a plan exists is very hard in the worst case, but structure usually helps
- <u>Ignoring the delete lists gives an automatic heuristic, since facts then only accumulate</u>
- In our test greedy relaxed search expanded 32 states where blind search expanded 23,146, at the cost of longer plans
- A better estimate can cost more per state than it saves, so measure time as well as states
