# Development tasks

For anyone changing the site itself. Readers do not need any of this.

| To do this | Do this |
| --- | --- |
| Change the site name or description | Edit `SITE` in `src/config.ts`. |
| Add a subject | Add its data file in `src/data/`, list it in `src/data/subjects.ts`, and add `index.astro` and `[slug].astro` under `src/pages/<subject>/` (copy an existing subject's two files). |
| Write a topic's article | Add `src/content/articles/<subject>/<slug>.md` and follow [writing.md](writing.md). |
| Add, rename or move a topic | Edit the subject's file in `src/data/` (`system-design.ts`, `algorithms.ts` or `data-ai.ts`). Numbers follow the order. |
| Change colors or fonts | Edit the tokens at the top of `src/styles/global.css`. |
| Check everything | `npm run check` (article rules, type check and a full build). |
| Check the article rules | `npm run check:articles` (add a path to narrow it, such as `-- data-ai/`). `npm test` runs the tests of the checks themselves. |
| Check that pages fit every width | `npm run build && npm run check:layout` (needs Google Chrome; set `CHROME_PATH` if Chrome is not in the usual macOS place). |
| Automatic checks | `.github/workflows/check.yml` runs the tests, `npm run check` and the layout check on every pull request and every push to `main`. |
