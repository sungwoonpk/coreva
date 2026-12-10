// Tests for the article rules in scripts/lib/article-rules.mjs. Run with `npm test`.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { checkArticle, checkFileNames } from './lib/article-rules.mjs';

const topics = new Map([
  ['system-design/trade-offs', 'Thinking in Tradeoffs'],
  ['data-ai/a-star', 'A* Search'],
]);

const clean = `> A **cache** keeps a copy of data close to where it is used.

The textbook app is slow at noon.

## How a Cache Helps

It answers in 1 ms. See [Thinking in Tradeoffs](/system-design/trade-offs).

## Key Points

- A cache keeps copies close
- It trades memory for speed
- Entries expire
`;

const rules = (text, options = {}) => checkArticle(text, { topics, ...options }).map((p) => p.rule);
const with_ = (extra) => clean.replace('The textbook app is slow at noon.', extra);
const keyPoints = (n) => clean.replace(/## Key Points[\s\S]*$/, '## Key Points\n\n' + Array.from({ length: n }, (_, i) => `- Point ${i + 1}`).join('\n') + '\n');

test('a clean article has no problems', () => {
  assert.deepEqual(rules(clean), []);
});

test('the article must open with a callout', () => {
  assert.ok(rules('Plain start.\n\n' + clean).includes('callout'));
});

test('dashes are reported, but not inside code', () => {
  assert.ok(rules(with_('It is fast — very fast.')).includes('dash'));
  assert.ok(rules(with_('It is fast – very fast.')).includes('dash'));
  assert.ok(rules(with_('It is fast - very fast.')).includes('dash'));
  assert.deepEqual(rules(with_('```text\na — b\na - b\n```')), []);
  assert.deepEqual(rules(with_('| a | b |\n| --- | --- |\n| x - y | z |')), []);
  assert.deepEqual(rules(with_('A key-value store.')), []);
  assert.deepEqual(rules(with_('The Fisher–Yates shuffle, the road Dorm–Quad and pages 5–10.')), []);
});

test('Key Points holds three to five items', () => {
  assert.ok(rules(keyPoints(2)).includes('key-points'));
  assert.ok(rules(keyPoints(6)).includes('key-points'));
  assert.deepEqual(rules(keyPoints(3)), []);
  assert.deepEqual(rules(keyPoints(5)), []);
  assert.ok(rules(clean.replace(/## Key Points[\s\S]*$/, '')).includes('key-points'));
});

test('list items start with a capital and end without a period', () => {
  assert.ok(rules(with_('- starts lowercase\n- Fine')).includes('list-item'));
  assert.ok(rules(with_('- Ends with a period.\n- Fine')).includes('list-item'));
  assert.deepEqual(rules(with_('- k-means alternates two steps\n- t-SNE keeps neighbors\n- take(v): the best total\n- a ≡ b (mod n)\n- `code` first\n- **Bold** first')), []);
});

test('filler words and machine written hyphens are reported', () => {
  assert.ok(rules(with_('It is a crucial step.')).includes('wording'));
  assert.ok(rules(with_('We leverage the cache.')).includes('wording'));
  assert.ok(rules(with_('An in-memory store.')).includes('wording'));
  assert.ok(rules(with_('Billed per-user.')).includes('wording'));
  assert.deepEqual(rules(with_('Robust scaling uses the median.')), []);
});

test('links to sites anyone can edit are reported', () => {
  assert.ok(rules(with_('See [it](https://en.wikipedia.org/wiki/Cache).')).includes('source'));
  assert.ok(rules(with_('See [it](https://www.reddit.com/r/x).')).includes('source'));
  assert.deepEqual(rules(with_('See [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html).')), []);
});

test('a claim is not passed on as what a source says', () => {
  assert.ok(rules(with_('The documentation says to use a pool.')).includes('voice'));
  assert.ok(rules(with_("Redis's guide recommends a limit.")).includes('voice'));
  assert.ok(rules(with_('According to the paper, it is fast.')).includes('voice'));
  assert.deepEqual(rules(with_('The documentation says to use a pool.'), { exemptFromVoice: true }), []);
  assert.deepEqual(rules(with_('Write the documentation for the API.')), []);
  assert.deepEqual(rules(with_('Manual notes get skipped.')), []);
});

test('links to topics point at a real topic and use its title', () => {
  assert.ok(rules(with_('See [Missing](/system-design/missing).')).includes('link'));
  assert.ok(rules(with_('See [Tradeoffs](/system-design/trade-offs).')).includes('link'));
  assert.ok(rules(with_('See [1.3 Thinking in Tradeoffs](/system-design/trade-offs).')).includes('link'));
  assert.deepEqual(rules(with_('See [A\\* Search](/data-ai/a-star).')), []);
});

test('every figure has a caption', () => {
  assert.ok(rules(with_('<figure class="diagram">\n<div class="flow"></div>\n</figure>')).includes('figure'));
  assert.deepEqual(rules(with_('<figure class="diagram">\n<div class="flow"></div>\n<figcaption>What it shows</figcaption>\n</figure>')), []);
});

test('headings are in Title Case, with no "vs"', () => {
  assert.ok(rules(clean.replace('How a Cache Helps', 'How a cache helps')).includes('heading'));
  assert.ok(rules(clean.replace('How a Cache Helps', 'Cache vs Database')).includes('heading'));
  assert.deepEqual(rules(clean.replace('How a Cache Helps', 'What Is a Cache? Why the Cache Is `fast`')), []);
  assert.deepEqual(rules(clean.replace('How a Cache Helps', 'Why log n Is Small and k-means Works')), []);
});

test('copies made by file syncing are reported', () => {
  assert.deepEqual(checkFileNames(['trade-offs.md', 'trade-offs 2.md']).map((p) => p.file), ['trade-offs 2.md']);
  assert.deepEqual(checkFileNames(['trade-offs.md']), []);
});
