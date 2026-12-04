> **Provenance** is a record of where each piece of training data came from and on what terms it may be used. It matters because copyright, licenses and privacy law attach to data, and unrecorded sources can't be defended or removed later. The law differs by country and is still being decided, so this page raises the questions and does not answer them for any real use.

A model learns from examples, and every example came from somewhere. Book covers belong to publishers, descriptions belong to sellers or to publishers who wrote them, and a scraped web page belongs to whoever wrote it.

The textbook app can train a price model on its own sales records with little worry. The moment it adds a language model trained on scraped text, or a vision model trained on book photos, the question of rights arrives. This page is general information, not legal advice.

## Three Questions

| Question | Why It Matters |
| --- | --- |
| Was the data lawfully obtained and used under its terms? | Terms of service, licenses and contracts bind the user, whatever the model does |
| Does training or output copy protected material? | Copyright law, which varies by country and is being tested in court |
| Who owns what the model produces? | Affects whether the app can protect, license or sell its outputs |

## What the US Copyright Office Has Said

The US Copyright Office has published a multi-part report on copyright and artificial intelligence. Two parts bear on these questions. Both are the Office's analysis and recommendations, not court rulings.

**Outputs, January 2025.**

Part 2 of the report, on copyrightability, concluded that questions of copyrightability and AI can be resolved under existing law. Using AI tools to assist human creativity does not affect the availability of protection for the output.

Copyright protects the original expression created by a human author, even if the work includes AI-generated material. It does not extend to purely AI-generated material, or to material where there is insufficient human control over the expressive elements. Based on current technology, prompts alone do not provide sufficient control.

Human authors are entitled to protection for what they contribute: perceptible human expression in the output, creative selection and arrangement, and creative modifications. Whether contributions suffice is decided case by case.

For the app, a listing description written by a model from a seller's notes may carry little protection of its own.

**Training, pre-publication version released May 2025.**

Part 3, on generative AI training, notes that dozens of lawsuits are pending in the United States, focused on fair use. It says several stages in building generative AI involve using copyrighted works in ways that implicate owners' exclusive rights, and the key question is whether those acts can be excused as fair use.

The Office wrote that various uses in training are likely to be transformative, but whether they are fair depends on what works were used, from what source, for what purpose and with what controls on the outputs. It added that making commercial use of vast troves of copyrighted works to produce expressive content that competes with them in existing markets, especially where access was illegal, goes beyond established fair use boundaries.

It saw licensing markets emerging and thought government intervention premature. The Office's page says a final version will follow, without substantive changes expected, and courts may decide differently.

## Other Countries

Rules differ. The EU's AI Act requires providers of general-purpose AI models to put in place a policy to comply with EU copyright law and to publish a summary of the content used for training, according to a template from the AI Office, as [AI Regulation and the EU AI Act](/data-ai/ai-regulation) details. A product sold in several places has to satisfy each.

## The State of Dataset Records

Longpre and colleagues audited more than 1,800 text datasets for licensing and attribution, as the Data Provenance Initiative. They found license omission above 70% and error rates above 50% on widely used dataset hosting sites. A license field copied from a hosting site is therefore weak evidence. For a team gathering data, the work is to trace each dataset to its original source and read the terms there.

If an organization trains on a catalog of 1,000 datasets and 70% lack a license, then 700 datasets need manual review. At 30 minutes each, that is 350 hours of work. The number is arithmetic from the audit's headline rate and our assumed review time, and it explains why provenance is cheapest to record at the time data is collected.

## A Provenance Record

| Field | Example |
| --- | --- |
| Source | Seller-written listings from the app's database |
| Owner and rights holder | The sellers, who granted the app a license in its terms of service |
| License or terms | Terms of service version and date, with the scope of the grant |
| Date and method of collection | Exported on a date, by a named job |
| Personal data | Seller names and phone numbers, removed before training |
| Allowed uses | Training internal models, not resale of the data |
| Restrictions | Removal on seller request within a stated time |
| Transformations | Cleaning steps, filters and deduplication |
| Hash and location | A fingerprint, so you know which snapshot trained which model |
| Reviewer | Who checked the terms, and when |

[Model Cards and Datasheets](/data-ai/documentation) collects this in a datasheet, [Metadata, Catalogs and Lineage](/data-ai/metadata-lineage) provides the machinery to track it, and [Model Registries and Versioning](/data-ai/model-registry) links the data snapshot to each model version. When a source is questioned, those links tell you which models are affected.

## Sources for the App

| Source | Main Question |
| --- | --- |
| Sales and listing history | Do the terms of service allow model training? |
| Seller photos of books | The seller took the photo, but the cover design belongs to the publisher |
| Publisher descriptions and cover images | A license is needed before using them for training |
| Public domain editions | Is it really public domain in the relevant countries? |
| Scraped web text | Terms of the site, and the fair use or text-and-data-mining rules where you operate |
| Synthetic data from another model | The terms of that model's provider, and what it may have copied |

## Practical Steps

- Decide the sources before collecting, and record them as you go
- Prefer data you own or have licensed, and keep the license text
- Give people a way to remove their data, and know which model versions used it
- Respect machine-readable opt-outs where they exist, and record that you did
- Review output risk too: a model that can reproduce training text, as in [Memorization and Privacy Attacks](/data-ai/privacy-attacks), raises copyright questions beyond privacy
- Get legal advice for any use that is commercial, large or sensitive

Provenance also serves security. Knowing what went in lets you find the models affected when a source turns out to be poisoned, as [Data Poisoning and Supply Chain Risks](/data-ai/poisoning) describes.

## Key Points

- Rights attach to data and models inherit the problem, so record source and terms when collecting
- The US Copyright Office concluded that purely AI-generated material is not copyrightable and that prompts alone are not enough control
- Its training analysis says fair use depends on the works, source, purpose and output controls, and it is still being decided in courts
- <u>An audit of over 1,800 text datasets found license omission above 70% and errors above 50% on major hosting sites, so trace to the original source</u>
- Keep a provenance record per dataset linked to each model version, and get legal review for real use
