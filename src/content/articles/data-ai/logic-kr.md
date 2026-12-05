> **Logic** gives machines a way to store facts and rules and to derive what follows from them, with a guarantee that conclusions are true whenever the premises are. **Knowledge representation** is deciding what to write down and in what form. The strength is exactness and explanation, and the limits are that someone must write the knowledge, and that richer languages make reasoning more expensive.

[Constraint Satisfaction](/data-ai/csp) described rules between choices. Logic goes further: it describes what is true, so that a program can answer questions nobody wrote a procedure for. [A Short History of AI](/data-ai/ai-history) told how rule systems rose and stalled. This page covers the ideas that remain in use.

## Propositions and Entailment

**Propositional logic** has symbols that are true or false, such as `Damaged` or `Flagged`, joined by not, and, or, if-then. A **model** is one assignment of true or false to every symbol. With n symbols there are 2 to the power n models.

A set of sentences **entails** a conclusion when the conclusion is true in every model where all the sentences are true. That is the whole meaning of "follows from". A direct method checks every model, which takes time that doubles with each symbol. Entailment is equivalent to showing that the sentences plus the negation of the conclusion have no model, a **satisfiability** question.

## Forward Chaining

Many practical rules have the shape "if these are all true, then this". **Forward chaining** repeatedly takes any rule whose conditions are known and adds its conclusion, until nothing new appears. With rules for the app:

| Rule | If | Then |
| --- | --- | --- |
| 1 | New seller and price far below market | Suspicious |
| 2 | Suspicious and reported by a buyer | Needs review |
| 3 | Needs review and no reviewer available | Hold listing |

Given the facts "new seller", "price far below market" and "reported by a buyer", chaining fires rule 1, then rule 2. It stops there unless "no reviewer available" is also known. Each conclusion has a trail of rules behind it, which is an explanation for free. This is the heart of rule engines.

## Satisfiability and DPLL

To check a general set of sentences, write them as a list of **clauses**, each an "or" of symbols or negated symbols, and ask whether some assignment makes every clause true. The classic search procedure, **DPLL**, backtracks over assignments with three shortcuts: stop early when the answer is settled, assign a symbol that appears in only one sign, and assign any clause with a single remaining literal at once.

Modern solvers add **conflict-driven** learning: when a branch fails, they record a new clause that blocks the same mistake elsewhere, as the MiniSat solver describes.

SAT is NP-complete, yet solvers handle huge industrial instances. The difficulty depends on structure. Selman, Mitchell and Levesque showed that random formulas are easy at the extremes and hard in between. We ran a simple DPLL on random formulas with 75 symbols and three literals per clause, 100 formulas per ratio of clauses to symbols.

| Clauses per Symbol | Formulas Satisfiable | Median Search Calls |
| --- | --- | --- |
| 2 | 100% | 37 |
| 3 | 100% | 26 |
| 4 | 88% | 58 |
| 4.3 | 52% | 156 |
| 4.6 | 9% | 137 |
| 6 | 0% | 55 |
| 8 | 0% | 27 |

<figure class="chart">
<div class="hbars" role="img" aria-label="Median DPLL calls by clause to symbol ratio">
<div class="hbar"><span>Ratio 2</span><span class="track"><span class="fill" style="--w: 24%"></span></span><span class="value">37</span></div>
<div class="hbar"><span>Ratio 3</span><span class="track"><span class="fill" style="--w: 17%"></span></span><span class="value">26</span></div>
<div class="hbar"><span>Ratio 4</span><span class="track"><span class="fill" style="--w: 37%"></span></span><span class="value">58</span></div>
<div class="hbar peak"><span>Ratio 4.3</span><span class="track"><span class="fill" style="--w: 100%"></span></span><span class="value">156</span></div>
<div class="hbar"><span>Ratio 6</span><span class="track"><span class="fill" style="--w: 35%"></span></span><span class="value">55</span></div>
<div class="hbar"><span>Ratio 8</span><span class="track"><span class="fill" style="--w: 17%"></span></span><span class="value">27</span></div>
</div>
<figcaption>Search peaks where about half the formulas are satisfiable, near 4.3 clauses per symbol</figcaption>
</figure>

With few clauses there are many solutions, so one is found quickly. With many, contradictions appear fast. In between, near 4.3, half the formulas are satisfiable and search works hardest, matching the paper's observation of a peak around that ratio.

## Richer Languages

Propositions can't say "every seller who has been reported twice is suspicious" without listing sellers. **First-order logic** adds objects, relations and the words "for all" and "there exists". It has sound and complete proof systems, meaning that what can be proved is valid and what is valid can be proved. Deciding whether a sentence follows has no procedure that always halts, so expressiveness comes at a price.

**Description logics** are restricted fragments built to describe categories and relations while staying decidable. The W3C's **OWL 2** ontology language provides classes, properties and individuals with formally defined meaning, and an ontology is a formalized vocabulary of terms shared by a community. Knowledge graphs store facts as links between entities and often borrow ontology ideas.

## Assumptions That Bite

- **Closed world or open world.** A database assumes that what isn't recorded is false: no row, no sale. Ontology languages like OWL assume the open world: unrecorded is merely unknown. The same query can give different answers
- **Monotonicity.** In classical logic, adding a fact never removes a conclusion. Everyday reasoning does: "birds fly" is retracted on learning the bird is a penguin
- **Uncertainty.** Logic says true or false, and the world often says probably, which is the subject of [Bayesian Networks](/data-ai/bayes-nets)
- **Knowledge acquisition.** Someone has to write the rules and keep them current

## Where It Is Used

Rule engines for business policy, access control, product configuration, type checking, hardware and software verification with SAT and related solvers, and schemas for data exchange. Learned models and logic are often combined: a classifier proposes, rules constrain, as in the guardrails of [AI Safety and Red Teaming](/data-ai/alignment-safety).

## Key Points

- Logic stores facts and rules and derives what is true in every model where they hold
- Forward chaining applies rules until nothing new appears and gives an explanation for each conclusion
- <u>Random satisfiability is hardest where about half the formulas have solutions, near 4.3 clauses per symbol in our test</u>
- Richer languages say more and cost more: full first-order inference may never halt
- Closed and open world assumptions give different answers to the same question
