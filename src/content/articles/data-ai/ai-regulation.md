> The **EU AI Act**, Regulation (EU) 2024/1689, is the first broad law on AI. It sorts systems by risk: some uses are banned, a defined list of high-risk uses carries heavy duties, some systems must tell people they are AI, and the rest face no new rules. General-purpose AI models have separate duties. Dates were revised in 2026, so check the current schedule. This page is general information, not legal advice.

Everything else in this part is voluntary: a team can adopt a fairness metric, a model card or a risk register, or not. Law changes that for some uses. If the textbook app has EU users, the AI Act may apply to it, whatever country the company is in.

This page describes how the Act is organized, where our app's features might fall, and what the rules ask for, based on the European Commission's own pages and the text on EUR-Lex.

## The Shape of the Act

The Commission describes four levels of risk for AI systems.

| Level | What It Means | Examples |
| --- | --- | --- |
| Unacceptable risk | Prohibited | Manipulative or deceptive techniques, social scoring, predicting criminal risk from profiling, untargeted scraping of faces, inferring emotions at work or school |
| High risk | Allowed, with strict requirements | Systems in listed areas such as employment, education, essential services and law enforcement |
| Transparency risk, sometimes called limited | Must disclose that people are dealing with AI or AI-made content | Chatbots, generated media |
| Minimal or no risk | No new obligations | Most AI in use, such as spam filters and recommenders in many settings |

The Act is organized by use, not by technology. The same classifier can be minimal risk in one product and high risk in another. A model that reviews listings for scams is a different thing from the same model screening job applicants.

## Prohibited Practices

The Commission says the Act prohibits nine practices.

They include: manipulation or deception that distorts behavior, exploiting vulnerabilities, social scoring, assessing or predicting the risk of a natural person committing a criminal offence, untargeted scraping of facial images from the internet or CCTV footage, inferring emotions of a person in workplaces and education institutions, biometric categorisation of protected characteristics, real-time remote biometric identification in publicly accessible spaces for law enforcement, with listed exceptions, and generating non-consensual sexual content or child abuse material.

The ninth was added by the 2026 amendment described below.

## High-Risk Systems

The Commission lists the high-risk areas as: critical infrastructure, education, product safety components, employment and workers, essential private and public services, remote biometric identification and emotion recognition, law enforcement, migration, asylum and border control, and administration of justice and democratic processes.

A system in these areas must meet requirements before it is placed on the market. They include a risk management system, data governance, technical documentation, logging, transparency to users, human oversight, and accuracy, robustness and cybersecurity.

Many correspond to earlier pages: [Managing AI Risk](/data-ai/ai-risk-management), [Model Cards and Datasheets](/data-ai/documentation), [Human Oversight and Automation Bias](/data-ai/human-oversight) and [Adversarial Examples](/data-ai/adversarial-examples).

## General-Purpose AI Models

The Act places separate duties on providers of general-purpose AI models, the kind behind language assistants. Providers must keep technical documentation up to date, put in place a policy to comply with Union law on copyright and related rights, and publish a summary of the content used for training according to a template from the AI Office.

Models with systemic risk, presumed when the compute used in training is greater than 10^25 floating point operations, carry more. Their providers must perform model evaluation according to standardised protocols and tools reflecting the state of the art, assess and mitigate systemic risks, report serious incidents and ensure cybersecurity.

The compute test links to [Counting FLOPs and Memory](/data-ai/compute-accounting), and the training-content summary to [Copyright, Licensing and Data Provenance](/data-ai/copyright-provenance).

## When It Applies

The Commission's page says the Act entered into force on 1 August 2024 and became applicable on 2 August 2026, with some exceptions, applying in stages:

| Part | Date |
| --- | --- |
| Prohibited practices and AI literacy | 2 February 2025 |
| Governance rules and obligations for general-purpose AI models | 2 August 2025 |
| Transparency rules | August 2026 |
| Ban on AI for non-consensual sexual content and child abuse material | 2 December 2026 |
| High-risk rules for the listed use cases | 2 December 2027 |
| High-risk rules for AI built into regulated products | 2 August 2028 |

The last two dates are later than the Act's original schedule. The Commission proposed an AI Omnibus on 19 November 2025, political agreement was reached on 7 May 2026, and it entered into force on 27 July 2026.

Its changes include the later dates for high-risk rules, the new ban in the table, simplifications for small businesses extended to small mid-caps, a larger role for the AI Office over systems built on general-purpose models, and more regulatory sandboxes.

Rules can change again, so read the Commission's current pages for yours.

## Penalties

The Commission's enforcement page and the Act's Article 99 set the highest tier of fines, for prohibited practices, at up to 35 million euros or 7% of total worldwide annual turnover, whichever is higher.

Other breaches carry up to 15 million euros or 3%, and supplying incorrect information to authorities up to 7.5 million euros or 1%. For small and medium enterprises the lower of the two amounts applies.

We saw these figures in a search summary of the official pages, not in the full article text, so confirm them before relying on them.

## The App

A first pass sorts our features by use. This is an illustration of the method, not a legal conclusion.

| Feature | Likely Level | Why |
| --- | --- | --- |
| Price suggestion | Minimal | Advice on a price a seller can change, in no listed high-risk area |
| Scam review that flags listings for people to check | Probably minimal, check | Not in a listed area on its face, but ask whether a flag can deny anyone an essential service |
| Listing description writer built on a third-party model | Transparency duties may apply | It generates text, and the model provider has the general-purpose duties |
| Using it to screen job applicants | High risk | Employment is a listed area, so the same techniques would be regulated |

## Working With the Rules

- **Inventory** your AI systems, their purposes and who is affected, which the risk framework already asks for
- **Classify by use**, and re-classify when a use changes
- **Document**, since technical documentation is required in several places
- **Check suppliers**: if you build on a general-purpose model, the provider carries its duties and you carry yours
- **Ask a lawyer** early. The Act has definitions, exceptions and guidance that this page can't cover

Regulation sets a minimum that others chose. It does not replace the choices in the previous pages, such as which fairness definition applies, which the law doesn't pick for you.

## Key Points

- The EU AI Act sorts AI by risk: banned uses, listed high-risk uses, transparency duties and minimal risk
- It classifies by use, so the same model can be minimal risk in one product and high risk in another
- General-purpose models have their own duties, including technical documentation, a copyright policy and a training-content summary
- <u>Dates moved in 2026: high-risk rules for listed use cases apply from 2 December 2027 and for regulated products from 2 August 2028</u>
- The Act sets a floor, and a legal review should confirm how it applies to a given product
