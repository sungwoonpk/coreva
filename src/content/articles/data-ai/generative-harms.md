> **Generative models** can cause harm that predictive models usually don't: they write false statements fluently, produce toxic or demeaning text, reveal private data, help bad actors, and flood the world with convincing content. A taxonomy of these harms helps to plan for them, and because many are rare, finding them takes far more testing than teams expect.

The price model returns a number, and a wrong number is easy to see. Suppose the app adds a language model that writes listing descriptions from a seller's notes. Its mistakes are sentences. Some are false, some are rude, some copy a stranger's text, and all are fluent. This page lists the kinds of harm that matter and shows why measuring them is hard.

## A Map of Harms

Weidinger and colleagues reviewed 21 risks of harm from language models in depth and grouped them into six areas. For each, we give an example from the description writer.

| Area | What It Covers | Example in the App |
| --- | --- | --- |
| Discrimination, exclusion and toxicity | Stereotypes, unfair treatment, hateful or offensive output | A description that describes a seller from one group in demeaning terms |
| Information hazards | Leaking private or sensitive data, or inferring it | The model repeats a previous seller's phone number from its training text |
| Misinformation harms | False or misleading content, bad advice | A listing claiming "latest edition" for a book that isn't |
| Malicious uses | Making scams, spam or harmful content easier | Mass-produced fake listings with convincing descriptions |
| Human-computer interaction harms | Over-trust, false sense of a person, manipulation | A seller believing the assistant verified their book's condition |
| Automation, access and environmental harms | Job effects, unequal access, resource use | Sellers without access getting worse listings, and the energy cost of the service |

Not every area applies to every product, and the table works as a checklist for a product review: for each row, ask whether the product could cause that harm, to whom, and how badly.

## Why These Are Hard to Measure

Most of these harms are rare per output and large in total. Suppose the writer produces a harmful description in 0.1% of cases. A team that tests 100 descriptions has a 9.5% chance of seeing even one.

| Harm Rate per Output | Chance of Seeing at Least One in 100 Tests | In 1,000 Tests | In 10,000 Tests | Tests Needed for a 95% Chance | Incidents per Million Outputs |
| --- | --- | --- | --- | --- | --- |
| 1% | 63% | 100% | 100% | 299 | 10,000 |
| 0.1% | 9.5% | 63% | 100% | 2,995 | 1,000 |
| 0.01% | 1.0% | 9.5% | 63% | 29,956 | 100 |

These are arithmetic from the formula 1 − (1 − p)^n and assume independent outputs. A rate of 0.01% sounds negligible until a service writes a million descriptions a day and produces 100 incidents. A clean result on a few hundred test prompts says little about rare harms. It says the common ones are not common.

## Finding Harms

**Human testing.** People try to break the system, known as red teaming. Perez and colleagues used a second language model to write test inputs for a 280 billion parameter chatbot, and uncovered tens of thousands of offensive replies, which shows how many a hand-written test set can miss. Their automatic approach reaches wide, and people reach creative attacks that no model proposes.

**Structured audits.** Write test prompts for each row of the table above, across the groups and topics that matter. For discrimination, fill templates with different names, groups and contexts and compare tone and content. For leakage, probe for text that looks like memorized training data, as [Memorization and Privacy Attacks](/data-ai/privacy-attacks) shows.

**Production monitoring.** Once live, sample outputs for review, offer users a report button, and watch for clusters, as in [Monitoring AI Systems in Production](/system-design/ai-monitoring). Real use finds harms no test set contained.

## Reducing Them

Defenses are layers, and none is complete:

| Layer | Examples | Weakness |
| --- | --- | --- |
| Data | Filter or remove toxic, private or copyrighted text before training | Filters miss things and can remove useful text about sensitive topics |
| Training | Preference tuning to prefer safe answers, as in [Reinforcement Learning from Human Feedback](/data-ai/rlhf) | Optimizing a proxy can be gamed |
| Prompting | Instructions that forbid unwanted content | Users can often override them, a weakness [AI Safety and Red Teaming](/data-ai/alignment-safety) covers |
| Retrieval | Ground answers in the seller's own notes or a catalog, as in [Retrieval-Augmented Generation (RAG)](/system-design/rag) | Wrong or missing documents still produce wrong text |
| Guardrails | Check inputs and outputs, as in [Guardrails](/system-design/guardrails) | Each check has misses and false alarms |
| Product design | Show drafts for the seller to edit and approve, label generated text | Over-trust still occurs |
| Monitoring and response | Reports, review queues, a way to roll back | Only after some harm has happened |

For the description writer, a seller approves every description, and the model is restricted to facts from the seller's own notes. These two choices remove most of the false claim and fake-listing risk at a small cost in convenience.

## Hallucination as a Harm

False statements are the most common harm in practice, covered in [Hallucination and the Limits of Language Models](/data-ai/hallucination). Its harm depends on use. A wrong edition number on a listing costs a buyer a book. A wrong dosage in a health setting costs far more. Match the defenses to the stakes, and where stakes are high, don't let the model act alone.

## Key Points

- Generative harms include toxicity, leaks, misinformation, malicious use, over-trust and wider social effects
- A product review can walk through each area and ask who could be hurt and how badly
- <u>A harm that occurs in 0.1% of outputs needs about 3,000 tests to have a 95% chance of being seen once</u>
- Combine red teaming, structured audits and production monitoring, since each finds different harms
- Layer defenses from data to design, and keep a person in the loop where stakes are high
