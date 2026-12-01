> A language model learns from its data. Web crawls, books and code are collected, filtered and **deduplicated** before training, and those choices strongly affect quality, memorization and evaluation. The mix matters as much as the amount.

Much of a model's character comes from its data: what it knows, how it writes and what it repeats.

## Sources

| Source | Strength | Weakness |
| --- | --- | --- |
| Web crawls, such as Common Crawl | Huge and varied | Noise, spam, repetition |
| Books and papers | Long, well written | Licensing, narrower |
| Code | Structured, testable | Narrow in style |
| Reference and forums | Facts and question formats | Errors, bias |
| Synthetic text | Targeted | Can inherit a model's mistakes |

Gao and colleagues' The Pile combined 22 sources into 825 GiB of English text, arguing that diversity helps. The FineWeb authors built a 15-trillion-token web dataset and documented how each filtering and deduplication step affected the resulting models, and found a filtered "educational" subset did much better on knowledge benchmarks.

## Filtering

Typical steps: extract text from web pages, keep chosen languages, drop pages that are mostly links or repeated lines, remove private data and unsafe content, and sometimes score quality with a small classifier. Every filter also removes something wanted. Filtering out "non-standard" English, for example, removes dialects.

## Deduplication

Web data repeats itself. Lee and colleagues found a single 61-word sentence repeated over 60,000 times in one common dataset, and showed that removing duplicates made models emit memorized text ten times less often, with no worse perplexity.

**Exact** matching misses near copies. **MinHash** estimates how many short word runs two documents share, so near copies can be found without comparing every pair. We injected 300 modified copies of paragraphs from this site into 9,185 paragraphs:

| Share of Words Changed | Caught by Exact Match | Caught by MinHash |
| --- | --- | --- |
| 0% | 100 of 100 | 100 of 100 |
| 2% | 36 of 100 | 99 of 100 |
| 10% | 2 of 100 | 71 of 100 |

A few changed words defeat exact matching. [Duplicates and Entity Resolution](/data-ai/duplicates-entity-resolution) covers the same ideas for records.

## Contamination

If test questions appear in the training text, scores overstate ability. Deduplication against evaluation sets helps and cannot find paraphrases, the problem [How Language Models Are Benchmarked](/data-ai/llm-benchmarks) returns to.

## Rights and Privacy

Collected text may be copyrighted or contain personal information, and models can reproduce passages. Laws and licenses differ and are changing. Record where data came from, honor removal requests and read [Copyright, Licensing and Data Provenance](/data-ai/copyright-provenance) and [Memorization and Privacy Attacks](/data-ai/privacy-attacks).

## Documenting

A dataset should come with a description of sources, filters, known gaps and intended use, as in [Model Cards and Datasheets](/data-ai/documentation).

## Key Points

- Quality, diversity and cleaning of pretraining data shape the model
- Duplicates waste training and increase memorization
- Near copies defeat exact matching: MinHash caught 71 percent when a tenth of the words changed, against 2 percent
- Filtering has costs, and test data must not leak into training
- <u>Document sources and filters, and deduplicate against your evaluation sets</u>
