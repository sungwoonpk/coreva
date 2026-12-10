// The rules from docs/writing.md that a program can check. Each problem is
// { line, rule, message }. scripts/check-articles.mjs runs these on every article.

// Short words that stay lowercase in a heading. Single letters and words with
// symbols or capitals (k-means, gRPC, n) are left alone.
const SMALL = new Set(['a', 'an', 'and', 'as', 'at', 'by', 'for', 'from', 'in', 'is', 'of', 'on', 'or', 'per', 'the', 'to', 'with']);
const MATH_WORDS = new Set(['log', 'mod', 'max', 'min', 'exp']);

const FILLER = /\b(crucial|seamless(ly)?|leverag(e|es|ed|ing)|delv(e|es|ed|ing))\b|in today's world/i;
const HYPHENS = /\b(in-memory|per-user|self-contained)\b/i;
// Sites anyone can edit, which we never learn from or link to.
const BANNED_HOSTS = /(^|\.)(wikipedia\.org|reddit\.com|stackoverflow\.com|stackexchange\.com|medium\.com|quora\.com)$/i;
// A claim passed on as what some documentation says. A source may be named for
// a result that belongs to it, but not as a way of relaying a general claim.
const SOURCE_SAYS = /\b(documentation|docs|guide|guidance|tutorial|whitepaper)(?:'s)?\s+(?:itself\s+|also\s+)?(says|states|describes|warns|recommends|advises|suggests|notes|explains)\b/i;
const ACCORDING_TO = /\baccording to (?:the |its |their )?[\w' ]{0,25}\b(documentation|docs|guide|paper|whitepaper)\b/i;
const TOPIC_LINK = /\[([^\]]+)\]\(\/(system-design|algorithms|data-ai)\/([a-z0-9-]+)(?:#[^)]*)?\)/g;

const withoutCode = (line) => line.replace(/`[^`]*`/g, '');

/**
 * @param {string} text the Markdown of one article
 * @param {{ topics: Map<string, string>, exemptFromVoice?: boolean }} options
 *   topics maps "subject/slug" to the topic title. exemptFromVoice is for
 *   articles whose subject is a paper or a system, which may name it freely.
 */
export function checkArticle(text, { topics, exemptFromVoice = false }) {
  const problems = [];
  const add = (line, rule, message) => problems.push({ line, rule, message });
  const lines = text.split('\n');

  const first = lines.findIndex((l) => l.trim() !== '');
  if (first === -1 || !lines[first].startsWith('>')) add(first + 1 || 1, 'callout', 'Open with a callout (a line starting with ">") that says what the thing is');

  let fence = false;
  let keyPoints = null;
  lines.forEach((raw, index) => {
    const n = index + 1;
    if (raw.startsWith('```')) {
      fence = !fence;
      return;
    }
    if (fence) return;
    const line = withoutCode(raw);
    const heading = line.match(/^#{2,6} (.+)$/);

    if (/^## Key Points\s*$/.test(line)) keyPoints = { line: n, items: 0, open: true };
    else if (heading && keyPoints) keyPoints.open = false;
    else if (keyPoints?.open && /^[-*] /.test(line)) keyPoints.items++;

    // An en dash joining two names or numbers (Fisher–Yates, 5–10) is fine.
    if (/—| – /.test(line)) add(n, 'dash', 'No em dashes or spaced en dashes; use a comma, a colon or a new sentence');
    if (!/^\|/.test(line) && /\w - \w/.test(line.replace(/\]\([^)]*\)/g, ''))) add(n, 'dash', 'No hyphen used as a dash; hyphens only inside real terms');
    if (FILLER.test(line)) add(n, 'wording', `Plain words over impressive ones: "${line.match(FILLER)[0]}"`);
    const hyphen = line.match(HYPHENS);
    if (hyphen) add(n, 'wording', `Write the plain compound, not "${hyphen[0]}"`);

    if (!exemptFromVoice) {
      const says = line.match(SOURCE_SAYS) ?? line.match(ACCORDING_TO);
      if (says) add(n, 'voice', `State the idea in our voice, not as what a source says: "${says[0]}"`);
    }

    for (const m of raw.matchAll(/\]\((https?:\/\/[^)\s]+)\)|href="(https?:\/\/[^"]+)"/g)) {
      const host = new URL(m[1] ?? m[2]).hostname;
      if (BANNED_HOSTS.test(host)) add(n, 'source', `Never link to ${host}`);
    }

    for (const m of raw.matchAll(TOPIC_LINK)) {
      const key = `${m[2]}/${m[3]}`;
      const label = m[1].replace(/\\(.)/g, '$1');
      if (!topics.has(key)) add(n, 'link', `No topic ${key}`);
      else if (/^\d+\.\d+\s/.test(label)) add(n, 'link', `Don't type the number; the build adds it: "${label}"`);
      else if (label !== topics.get(key)) add(n, 'link', `Link text "${label}" should be the topic title "${topics.get(key)}"`);
    }

    const item = line.match(/^\s*[-*] (.+)$/);
    if (item) {
      const [word, next = ''] = item[1].split(/\s+/);
      const plain = (w) => /^[a-z]{2,}$/.test(w.replace(/[,:;]$/, ''));
      if (plain(word) || (word === 'a' && plain(next))) add(n, 'list-item', `Start a list item with a capital letter: "${item[1].slice(0, 30)}"`);
      if (/[A-Za-z0-9)]\.$/.test(item[1])) add(n, 'list-item', `End a list item without a period: "${item[1].slice(-30)}"`);
    }

    if (heading) {
      const words = heading[1].replace(/\*/g, '').split(/\s+/);
      words.forEach((word, i) => {
        const w = word.replace(/^[("“]+|[?:,.)"”]+$/g, '');
        if (/^vs\.?$/i.test(w)) add(n, 'heading', 'No "vs" in a heading');
        else if (/^[a-z]{2,}$/.test(w) && !MATH_WORDS.has(w) && (i === 0 || !SMALL.has(w))) add(n, 'heading', `Title Case: "${w}" needs a capital letter`);
      });
    }
  });

  if (!keyPoints) add(lines.length, 'key-points', 'End with a "## Key Points" list');
  else if (keyPoints.items < 3 || keyPoints.items > 5) add(keyPoints.line, 'key-points', `Key Points has ${keyPoints.items} items; it should have three to five`);

  for (const m of text.matchAll(/<figure[\s\S]*?<\/figure>/g)) {
    if (!m[0].includes('<figcaption')) add(text.slice(0, m.index).split('\n').length, 'figure', 'A figure needs a <figcaption> that says what it shows');
  }
  return problems.sort((a, b) => a.line - b.line);
}

/** Copies made by file syncing, such as "trade-offs 2.md", are never articles. */
export function checkFileNames(names) {
  return names.filter((name) => / \d+\.[a-z]+$/.test(name)).map((file) => ({ file, rule: 'stray-copy', message: 'A copy made by file syncing; delete it' }));
}
