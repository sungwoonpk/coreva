> **AI risk management** is a continuing process for finding the ways an AI system could cause harm, estimating how likely and how bad each is, deciding what to do, and watching whether it happened. The NIST framework organizes it into Govern, Map, Measure and Manage, and is voluntary. It leaves acceptable risk to the organization to decide and write down.

Each page of this part has been about one kind of risk: biased outcomes, leaked data, attacked models, over-trusted reviewers. A team shipping the app's price suggestion and review system faces all of them together, and a long list of separate worries isn't a plan. This page ties them into a process that decides what to fix first and who is responsible.

## What the Framework Is

The National Institute of Standards and Technology released AI RMF 1.0 in January 2023. It describes itself as intended for voluntary use, and it is non-sector-specific and use-case agnostic. NIST released a Generative AI Profile, NIST AI 600-1, on July 26, 2024. NIST's page also says the framework is being revised as part of the White House AI Action Plan, so check for the current version.

The framework defines risk as the composite measure of an event's probability of occurring and the magnitude of the consequences. Impacts can be positive, negative or both. When considering the negative impact, risk depends on the size of the harm if the event occurs and the likelihood of it occurring, and the harm can fall on individuals, groups, communities, organizations, society, the environment and the planet.

It lists characteristics of trustworthy AI systems: valid and reliable, safe, secure and resilient, accountable and transparent, explainable and interpretable, privacy-enhanced, and fair with harmful bias managed. Many of these correspond to pages of this part: interpretability, fairness, privacy and security. The framework notes that tradeoffs exist among them, as [Tradeoffs Between Fairness Definitions](/data-ai/fairness-tradeoffs) showed for fairness.

## The Four Functions

| Function | What It Does | In the App |
| --- | --- | --- |
| Govern | A cross-cutting function that sets policies, roles, culture and risk tolerance, and is infused through the others | Name an owner for each model, require a model card and a review before release, keep an inventory of AI systems, plan for retiring them |
| Map | Establishes the context to frame risks for a system | Who uses the price suggestion and the review system, who they affect, what could go wrong, what is out of scope |
| Measure | Uses quantitative, qualitative or mixed methods to analyze, assess, benchmark and monitor risk | Error by slice, fairness gaps, membership inference tests, red team results, reviewer catch rates |
| Manage | Allocates resources to the risks mapped and measured, with plans to respond, recover and communicate about incidents | Fix, mitigate, accept or stop, with rollback and incident plans |

The framework says that AI systems should be tested before deployment and regularly while in operation. It also says that Measure draws on what Map found and informs Manage, so a measurement that no one mapped as a risk wastes effort, and a mapped risk with no measurement can't be managed.

## A Risk Register for the App

A register lists each risk with its likelihood, impact, evidence, owner and treatment. We scored likelihood and impact from 1 to 5 using the evidence from earlier pages. The scores are our judgment for this example and not a standard scale. Priority is likelihood times impact.

| Risk | Evidence From This Book | Likelihood | Impact | Priority | Treatment |
| --- | --- | --- | --- | --- | --- |
| Price drift after a market change | One subject's suggestions were about $5 too high after an event, in [Splitting Data Over Time](/data-ai/time-splits) | 5 | 3 | 15 | Monitor by subject, retrain by trigger |
| Suggestions anchor prices, so the model learns itself | With 95% of sellers following, bias stayed at −22% for 18 months, in [Technical Debt in ML Systems](/data-ai/ml-technical-debt) | 3 | 4 | 12 | Keep a group that sees no suggestion |
| Unequal flagging of sellers by campus | Flag rates of 8.9% and 19.9%, false positive rates of 5.3% and 11.2%, in [Group Fairness Metrics](/data-ai/fairness-metrics) | 4 | 4 | 16 | Choose a fairness metric, document, review monthly |
| Reviewers rubber-stamp flags | A reviewer skipping checks 9 times in 10 added 0.2 points, in [Human Oversight and Automation Bias](/data-ai/human-oversight) | 4 | 3 | 12 | Catch trials, workload limits |
| Poisoned listings | 6 poisoned images in 1,200 gave a 69% backdoor success rate, in [Data Poisoning and Supply Chain Risks](/data-ai/poisoning) | 2 | 4 | 8 | Cap rows per seller, inspect, test for triggers |
| Training data leak | An unregularized model leaked at 0.80 AUC, in [Memorization and Privacy Attacks](/data-ai/privacy-attacks) | 2 | 3 | 6 | Regularize, test with an attack before release |

Sorting by priority gives the work order: the fairness gap, then drift, then the anchoring loop and reviewer behavior. Poisoning and leakage rank lower because they are less likely here, not because they are harmless. A register is a living document: when evidence changes, so do the scores.

## Treating a Risk

For each risk the team picks one:

- **Mitigate**, by reducing likelihood or impact, which is most of the work
- **Avoid**, by not doing the thing, such as removing automatic posting
- **Transfer**, by moving it to someone better placed to carry it, such as insurance or a contract
- **Accept**, knowingly, with a name and a date on the decision

Accepting needs a risk tolerance, and the framework does not prescribe one. It can help prioritize risks but leaves it to the organization to decide what is acceptable, which is a management and governance decision and cannot be derived from a model's accuracy.

## Making It Routine

- **At design**, map the context and decide whether to build, as in [Requirements for ML Systems](/data-ai/ml-requirements)
- **Before release**, measure against the register and attach the model card from [Model Cards and Datasheets](/data-ai/documentation)
- **After release**, monitor the measures that matter, as in [Monitoring AI Systems in Production](/system-design/ai-monitoring), and run incident reviews as in [Incidents and Postmortems](/system-design/postmortems)
- **On change**, such as a new data source or a new use, update the map
- **At the end**, retire the system deliberately, since the framework's governance subcategories include inventorying AI systems and decommissioning them

Compliance and risk management overlap without being the same. A law sets a floor that someone else chose, and a risk process covers harms the law doesn't mention, as [AI Regulation and the EU AI Act](/data-ai/ai-regulation) shows for one legal regime.

## Key Points

- Risk is the combination of how likely a harm is and how bad it would be
- The NIST framework has four functions, Govern, Map, Measure and Manage, and is voluntary
- It doesn't set risk tolerance, so the organization must decide and record what it accepts
- <u>A risk register that scores each risk, cites the evidence and names an owner turns separate worries into an order of work</u>
- Repeat the process at design, release, change and retirement
