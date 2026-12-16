# Coreva

A text-first study guide with one ordered roadmap per subject: **System Design** (fundamentals, building blocks, distributed systems, patterns and the classic papers), **Algorithms** (the data structures, techniques and strategies behind coding problems) and **Data & AI** (from data and math through machine learning and language models to the landmark papers). It is for learning concepts, not for practicing exercises.

## Status

All three subjects are fully written:

| Subject | Phases | Topics |
| --- | --- | --- |
| System Design | 9 | 187 |
| Algorithms | 11 | 137 |
| Data & AI | 14 | 260 |

Each subject's front page shows its phases and groups; groups expand to show topics, and a search field filters the page as you type. Home shows a slowly turning planet in the logo's colors, with one moon per subject circling it. The header has search across all subjects, a toggle between the dark theme (the default) and the light one, and a menu for Home and the subjects. Each article ends with a "Mark as read" button; the roadmap then shows a check on that topic and how much of each phase and subject is read, kept in your browser only. A topic without an article says "Coming soon."

## Why this shape

| Choice | Why |
| --- | --- |
| Few phases, many numbered topics | Easy to see where you are (`4.12`), and topics can grow without reshaping the roadmap. |
| One topic, one article | Small focused reads, simple progress, simple links between topics. |
| Static site (Astro) | Fast, no server, writing is plain Markdown. |
| Roadmap as a data file | The site structure comes from one place, so reordering is a one-line change. |

## Run it

Needs Node 22.23.4 or newer.

```sh
npm install
npm run dev      # http://localhost:4321
```

## Docs

| Doc | What is in it |
| --- | --- |
| [docs/design.md](docs/design.md) | Visual design, tokens, theming, search. |
| [docs/development.md](docs/development.md) | Changing the site: adding subjects and topics, checks, automatic checks. |
| [docs/roadmap.md](docs/roadmap.md) | How the roadmap data works and how topics become articles. |
| [docs/writing.md](docs/writing.md) | How articles read: voice, shape, sources, diagrams. |
| [sims/](sims/README.md) | Scripts behind the numbers in the articles, and which ones are missing. |
| [docs/decisions/](docs/decisions/) | Short records of the decisions that shape the project: static site, roadmap as data, nine phases, distributed data in one phase, our own patterns, subjects and the Algorithms roadmap, its revision, and the Data & AI roadmap. |
