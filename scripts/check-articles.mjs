// Checks every article in src/content/articles against the rules in
// docs/writing.md that a program can check (see scripts/lib/article-rules.mjs),
// and that every roadmap topic has an article and every article a topic.
// Plain Node, no dependencies.
//
//   npm run check:articles
//   npm run check:articles -- data-ai/knn     only articles whose path contains this
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { checkArticle, checkFileNames } from './lib/article-rules.mjs';

const root = fileURLToPath(new URL('..', import.meta.url));
const filter = process.argv[2] ?? '';
const SUBJECTS = ['system-design', 'algorithms', 'data-ai'];

// Reads each subject's roadmap data file (src/data/<subject>.ts) as text, so the
// check needs no TypeScript. Returns the topic titles and the topics that are
// about a paper or a system, which may name it freely.
function readRoadmaps() {
  const topics = new Map();
  const exempt = new Set();
  const quoted = String.raw`(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")`;
  const token = new RegExp(String.raw`^ {4}slug: '([a-z0-9-]+)'|\[\s*'([a-z0-9-]+)'\s*,\s*${quoted}`, 'gm');
  for (const subject of SUBJECTS) {
    const text = readFileSync(`${root}src/data/${subject}.ts`, 'utf8');
    let phase = '';
    for (const m of text.matchAll(token)) {
      if (m[1]) {
        phase = m[1];
        continue;
      }
      const key = `${subject}/${m[2]}`;
      topics.set(key, (m[3] ?? m[4]).replace(/\\(.)/g, '$1'));
      if (m[2].startsWith('paper-') || (subject === 'system-design' && phase === 'classic-systems')) exempt.add(key);
    }
  }
  return { topics, exempt };
}

const { topics, exempt } = readRoadmaps();
const failures = [];
const report = (file, line, rule, message) => failures.push(`${file}${line ? ':' + line : ''}  ${rule}: ${message}`);
let checked = 0;

for (const subject of SUBJECTS) {
  const dir = `${root}src/content/articles/${subject}`;
  const names = existsSync(dir) ? readdirSync(dir) : [];
  for (const p of checkFileNames(names)) report(`${subject}/${p.file}`, 0, p.rule, p.message);
  const slugs = new Set();
  for (const name of names.filter((n) => n.endsWith('.md') && !checkFileNames([n]).length)) {
    const slug = name.slice(0, -3);
    const key = `${subject}/${slug}`;
    slugs.add(slug);
    if (!topics.has(key)) report(key + '.md', 0, 'orphan', 'No roadmap topic has this slug');
    if (!key.includes(filter)) continue;
    checked++;
    const text = readFileSync(`${dir}/${name}`, 'utf8');
    for (const p of checkArticle(text, { topics, exemptFromVoice: exempt.has(key) })) report(key + '.md', p.line, p.rule, p.message);
  }
  if (!filter) for (const key of topics.keys()) if (key.startsWith(subject + '/') && !slugs.has(key.slice(subject.length + 1))) report(key, 0, 'missing-article', 'A roadmap topic without an article');
}

for (const line of failures) console.log(line);
console.log(`${checked} articles checked: ${failures.length} problems`);
process.exit(failures.length ? 1 : 0);
