# Design

Simple and quiet, in the spirit of Apple's own sites: system font, lots of white space, one blue accent, grouped lists with hairline dividers, and smooth but small motion. Nothing is on the page unless it helps you find or read a topic.

## Identity

The header shows the logo and the name, **Coreva**. The name links to Home. Browser tabs read `Coreva` on Home, the subject name on a subject's roadmap ("System Design", "Algorithms", "Data & AI"), and `<topic> · Coreva` on a topic.

The logo is the artwork in `docs/assets/logo-source.png`, a transparent PNG, cropped to the shape. It sits directly on the page in both themes.

| File | Use |
| --- | --- |
| `public/logo.png` | Header, shown at 19px, 13px left of the name (128px file for sharp high-density screens). Its center sits on the band from the top of the tall letters to the baseline, which is how the eye reads the name. |
| `public/favicon.png` | Browser tab icon, 64px. |
| `public/apple-touch-icon.png` | Home screen icon on iOS, 180px, the logo on white (iOS needs an opaque icon and rounds it). |

## Pages

- **Home (`/`)** is a plain page with a small ocean planet in the middle and one moon per subject circling it on a thin orbit, each with the subject's name under it (`src/components/Moons.astro`). A moon passes in front of the planet and behind it; its name stays above the planet, and while the moon is hidden behind the planet a faint copy of it and its name show through, so it can still be seen and clicked. A moon stops under the pointer or keyboard focus, and the orbit narrows to fit small screens. Home has no search button in the header, since there is nothing on the page to search. The planet (`src/components/Globe.astro`, WebGL2) is all sea in the logo's colors: currents of deep blue, sky, lavender and pink drift past each other, thin clouds drift (there are no waves), and a soft atmosphere fades from blue to white with a trace of pink. The currents and clouds are baked once into a cube map (no seams, no pinched poles), so each frame stays smooth. It turns slowly on its own axis; drag to turn it in any direction, all the way round, and a flick glides before the slow turn comes back. Without WebGL2 the logo is shown; with reduced motion it holds still but can still be turned by hand.
- **Subjects.** The site holds several subjects, each under its own path: System Design at `/system-design`, Algorithms at `/algorithms` and Data & AI at `/data-ai`. All of them use the same two components, `RoadmapPage` and `TopicPage`. The menu button at the far right of the header lists Home and the subjects and marks the current one; it closes on outside click or Escape, instantly (a menu still fading out would cancel the page transition).
- **Roadmap (`/system-design`, `/algorithms`, `/data-ai`)** is a subject's front page. A side list of phases (always shown, current one highlighted as you scroll) and, for each phase, a rounded list of its groups. A group expands to show its numbered topics.
- **Topic (`/<subject>/<slug>`)** is a reading column with a back link, the number, the title, the article, and previous/next links. On wide screens a sticky folded map of the whole subject sits on the left (`src/components/SideNav.astro`): the phase and the group being read are open, showing only their topics (for 1.1 that is 1.1, 1.2 and 1.3), and every other group and phase is a folded row, so a reader can jump to any topic without going back to the front page. It is hidden on narrow screens. A topic without an article keeps its text in the same place. Article text is 18px with generous line height, short sections under clear headings, plain tables, and boxes-and-arrows diagrams built in HTML so they follow the theme (`src/styles/article.css`). Until an article exists the page says "Coming soon."
- **Read marks.** A button under each article toggles "Mark as read" and "Read". The marks live in this browser only (`localStorage`, key `read`, a list of topic paths such as `/data-ai/paper-gan`; `src/lib/read.ts`), so there is no account and nothing is sent anywhere. The roadmap shows a small blue check at the end of a read topic's row, `2 / 4` in place of a group's count once something in it is read, `2 of 22 read` beside a phase's name, and under the subject title a total with a thin bar (always shown, "0 of 187" at first), a Reset link once something is read (it asks first and clears only that subject) and a link to the next topic: "Start with 1.1 ..." before anything is read, then "Continue with 14.13 ..." for the first unread topic after the last one read (the first unread one from the top if nothing follows). The topic page's side map puts a small blue dot after a read topic. Marks update at once in every open tab. If storage is blocked, the pages work and nothing is kept.
- **Not found (`404.html`)** is a short page for any address that does not exist: "404", a plain sentence and links to Home and each subject, inside the normal header (so search still works). The host serves it for unknown paths. The layout check includes it.
- **Skip link.** The first thing a keyboard user tabs to is a "Skip to content" pill that jumps past the header to the page's `main` element. It stays off screen until focused.
- **Keys on a topic page.** `j` goes to the next topic and `k` to the previous one (the Next and Previous links at the bottom). They do nothing while typing in a field or with Ctrl, Cmd, Alt or Shift held.
- **Printing.** Print or Save as PDF gives the page itself in light colors, whatever the theme: no header, side map, Previous and Next links, read button or footer, and a table row or code block is not split across pages.
- **Footer** on every page: the last updated date (the last commit's date, or the build date without git history).

## Search

Search covers phase titles and topic titles of every subject. In the dialog, the current subject's results come first and other subjects' results name their subject. Every term must appear; `-` and `/` count as spaces, so "trade off" finds "Trade-offs". Matches are shown in the accent color.

- **On the roadmap**, the field under the title filters the page in place: phases and topics that match stay, groups with a match open, the rest hides. Enter opens the first matching topic, Esc clears and restores the page as it was.
- **The header icon** opens a search dialog with arrow-key navigation, on every page.
- `Cmd/Ctrl+K` and `/` focus the roadmap field on the roadmap and open the dialog on other pages.

Matching lives in `src/lib/match.ts` and is shared by both.

## Tokens

All colors and fonts are CSS custom properties at the top of `src/styles/global.css`. Components only use tokens. The header has a hairline under it so content scrolling beneath stays clearly separate, and it stays still during page transitions.

| Token | Use |
| --- | --- |
| `--bg`, `--surface`, `--surface-hover` | Page, grouped lists, hover state. |
| `--border` | Hairline dividers. |
| `--text`, `--muted` | Body text and secondary text. |
| `--accent` | Links and the back link. |
| `--term` | Bold terms where they are defined, and highlighted parts of figures. |
| `--bad` | Parts of a figure that are wrong or failing. |
| `--orbit` | The moons' orbit on Home. |

## Light and dark

- Dark is the default, whatever the operating system prefers. It uses a true black page with `#1c1c1e` lists.
- The header button switches it and the choice is saved in `localStorage` under `theme`.
- A tiny inline script in `<head>` applies the saved choice before first paint, so there is no flash.
- The explicit choice is a `data-theme="light|dark"` attribute on `<html>`. Pages are built with `dark`, and a saved choice replaces it.

## Motion

Colors ease over 0.2 to 0.3s, rows nudge their chevron on hover, in-page jumps scroll smoothly, and page-to-page navigation uses the browser's cross-document view transition (no JavaScript). On Home, clicking the name does not reload the page. All of it is switched off for `prefers-reduced-motion`.
