# Maintaining and resuming the project

**Status (December 2026): development is paused.** `main` is at **v0.13.0** and is the only branch. There are no open pull requests and no work in progress anywhere else. Everything needed to rebuild, test, release and resume lives in this repository.

Read this file first when picking the project back up, then [`README.md`](../README.md) (features), [`SPEC.md`](SPEC.md) (product spec, decisions, MVP gaps) and [`HISTORY.md`](HISTORY.md) (what each milestone and PR added).

## State at pause

- 115 unit tests pass; `npx tsc -b` and `npx oxlint` are clean.
- Last merged work: PR #16 (removed unused code, no behavior change) and PR #15 (docs cleanup, `scripts/build-single-file.py`, `npm run build:tester`).
- Toolchain: Node with npm, TypeScript 7 (strict, `erasableSyntaxOnly`), React 19, Vite 8, Vitest 5, oxlint, Zod 4. Python 3 for the tester build. Exact versions are pinned in `package-lock.json`.
- Nothing is hosted. The tool runs locally in Chrome, and the DM screen-shares the Player screen window over Discord.

## Rebuild from scratch

```bash
git clone https://github.com/j4tmdymhd7-png/map-generator
cd map-generator
npm ci
npm run typecheck && npm run lint && npm test
npm run dev           # http://localhost:5173
npm run build:tester  # writes Dungeon-Map-Generator-v<version>.html
```

`npm run build:tester` builds with `--base ./` and runs `scripts/build-single-file.py`, which inlines the JS, CSS and favicon into one HTML file. Testers double-click that file in Chrome. Saves (IndexedDB), pop-ups and the Player screen all work from `file://`. Testers keep their saves only if the new file sits in the same folder as the old one; otherwise they Export from the old file and Import into the new one. The output file is git-ignored.

A hosted test page also existed as a private Claude artifact built from `dist/` (`npx vite build --base ./`, then `index.html`, `favicon.svg` and the two hashed files in `dist/assets/`). Any static host serves the same files.

## Conventions

- **Accessibility:** meaning is carried by shape, line, pattern and symbol, never by color alone. The UI is monochrome. Any color work keeps neighboring terrains at least 1.4:1 apart in brightness; `src/renderer/palette.test.ts` enforces it.
- **Top bar:** tool name, the version right beside it, and an abbreviated build date. Bump `version` in `package.json` with each feature PR.
- **Uncluttered screen:** explain features in tooltips and the How to use dialog (`src/HelpDialog.tsx`), not in on-screen text. Update the help whenever a feature changes.
- **Content:** rules come from SRD 5.2.1 (CC-BY-4.0) only. Never commit book text, official art or monster stats from published books. Imported stats belong in the private in-browser Creature library.
- **Generators are seeded.** Bump the generator's version constant whenever a change alters the output for an existing seed (table in the README).
- **Before every PR:** `npx tsc -b`, `npx oxlint`, `npx vitest run`. Vitest does not type-check, so passing tests do not mean the build passes. For anything visual, compare before/after screenshots in a headless browser.

## Code gotchas

- TypeScript `erasableSyntaxOnly`: no enums and no constructor parameter properties.
- Files under `src/` (tests included) are type-checked as browser code: don't import `node:*` there.
- oxlint's React rules: no `setState` inside effect bodies (adjust state during render instead), no reading refs during render (sync them in `useLayoutEffect`/`useEffect`), and no `Math.random()` in components (use `createRng(randomSeed())`).
- Browser testing with Playwright: the How to use dialog opens on first visit, so close it first. Each launch is a fresh profile and starts a new campaign. A map square can be located by hovering and reading "Square x, y" in the status bar.
- Campaign files are schema v2 (`src/core/model/`); v1 files are upgraded on import, and imports get a fresh id.

## Reviewing outside patches

Patches have arrived as `.ts` files, often with Windows line endings. The process that worked:

1. Strip CR line endings (`sed 's/\r$//'`) and diff against **current `main`**. Earlier drafts were based on stale copies and would have undone merged fixes.
2. Apply on a scratch branch and run the three checks above.
3. Measure: stress-test generators over hundreds of seeds (errors, unreachable floor squares), take before/after screenshots, check contrast and a colorblind simulation for any color change, and time tile drawing in the browser.
4. Report what is good, what blocks, what is minor, and a recommendation.
5. If accepted: commit the patch exactly as submitted first (message says "(proposal)", which credits the author), commit the fixes separately, and open a PR with a table of fixes. PRs #13 and #14 are examples.

## Open items

Nothing below has been started. MVP gaps are listed in [`SPEC.md`](SPEC.md#mvp-gaps) (map editor and undo, fog brush, PNG export, player-safe export, multi-floor dungeons).

Roadmap:

- NPC routines and the world clock: schedules, patrols, follow/flee, time-of-day encounters. `Npc.schedule` and `Campaign.clock` exist in the data model, but nothing acts on them.
- Gold when buying: "Sell to…" on merchant cards hands over the item but does not take gold.
- Per-campaign libraries: creatures, items and used uniques are currently shared across all campaigns.
- Monster stat import into the private Creature library.
- SRD bestiary for the Creature library.
- Hosting or online sync (deliberately deferred).

Known small issues, not investigated:

- The toolbar wraps at 1400 px wide.
- The JS bundle is about 516 KB, over Vite's 500 KB warning.
- Player screen: a faint line sometimes shows along the map edge under fog.
- Color style: check that dark town streets still read differently from fog in the Player view.
- Interiors: benches could be used in more rooms.
