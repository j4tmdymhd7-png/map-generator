# Dungeon Map Generator

A browser-based map generator and grid encounter tool for D&D (2024 rules). Generate a dungeon, cave, building, town or wilderness, place tokens, and run exploration and combat with rules-aware movement previews. The DM is always the final authority.

Play happens over Discord: the DM runs the tool locally and screen-shares the **Player screen** window. There is no server or hosting.

> **Status:** development is paused at v0.13.0. To rebuild, release or resume, start with [`docs/MAINTAINING.md`](docs/MAINTAINING.md).

- [`docs/MAINTAINING.md`](docs/MAINTAINING.md): status, rebuild steps, conventions and open items
- [`docs/SPEC.md`](docs/SPEC.md): product spec, decisions, and what's left for the MVP
- [`docs/HISTORY.md`](docs/HISTORY.md): what each milestone and PR added

## Quick start

```bash
npm install
npm run dev          # local dev server
npm test             # unit tests (Vitest; does not type-check)
npm run typecheck    # tsc -b
npm run lint         # oxlint
npm run build        # type check + production build
npm run build:tester # single self-contained HTML file for testers (see Releasing)
```

## What it does (v0.13.0)

**Maps.** Pick a size and type from New map:

| Size | Types | Grid |
|---|---|---|
| Small | Tavern / inn, Manor | 28×26, 38×30 |
| Medium | Dungeon, Caves | 40×40 |
| Large | Dungeon, Cave system | 80×80 |
| Huge | Town, Forest | 120×120 |
| Gargantuan | Walled city, Wilderness | 200×200 |

- **Dungeons and caves:** seeded rooms (rectangle, round, cross, cavern) joined by cost-routed corridors with loops and dead ends, doors, furnishings (pillars, rubble, pits, statues) and entrance/exit stairs.
- **Interiors:** BSP floor plans with room roles and furniture (2×2 tables with chairs, benches, beds, counters, shelves, cabinets, rugs). Taverns and inns get a rear hall; every doorway keeps a clear approach square.
- **Towns and cities:** street grids, row houses with yards and alleys, wells and market stalls. Cities add walls, towers, gatehouses with lockable gates, a ring road and a river with bridges.
- **Forests and wilderness:** woods, undergrowth, clearings linked by a trail, streams, and in wilderness a lake and river with bridges.
- **Look:** pen-and-ink by default. View ▾ → Map style → **Color** colors outdoor maps only; dungeons, caves and interiors stay ink. Color is never the only cue: every terrain keeps its pattern, and neighboring terrains are at least 1.4:1 apart in brightness (`src/renderer/palette.test.ts`).
- Large maps are drawn in cached 16×16 tiles, so 200×200 maps stay sharp.

**Tokens and movement.**

- Portraits (shrunk to ~256 px WebP) or initials. Party, enemy and neutral are told apart by ring style (solid, spiked, dashed), not color. Footprints follow creature size.
- Select a token to see every square it can reach this turn; hover for the path, step markers (hollow squares mark difficult terrain) and cost in feet. Click to move, or use the arrow keys. Shift-click is the DM override. **Undo move** reverts token moves.
- Doors open as tokens walk through (a setting). Click or press O to open or close a door, Shift-click to lock.

**Exploration and combat.**

- Rounds (Next round / N), initiative (d20 + bonus, editable order), End turn, creatures joining mid-fight.
- Fog of war from party line of sight (30–120 ft): hidden, explored and visible squares. Reveal map and Re-shroud buttons.
- Random encounters (on demand or per round) and wandering monsters that only move where the party can't see. Each creature wanders, guards an area or stays put when unseen.
- Editable stat blocks (AC, HP, abilities, CR, actions, traits, notes) and the 2024 conditions as badges.

**Loot and libraries.**

- Creature and item libraries, editable and saved in the browser. Items can be excluded from random loot or marked unique (once per campaign).
- Each new map gets a hoard and chests scaled by party level (tiers 1–4); creatures can carry pocket loot. Defeated creatures drop their belongings.

**Campaigns, places and people.**

- Campaigns autosave in the browser (IndexedDB): every map, token, NPC, loot pile, door and fog state. Export / Import a `.campaign.json` file (schema v2; v1 files are upgraded; imports get a fresh id).
- Maps nest in a tree. Towns and wilderness get named points of interest (taverns, temples, smithies, bandit camps, hidden shrines…). **Go inside** (or E at the door) generates the interior on first entry; Leave returns to the door.
- NPCs are reference cards: name, occupation, how players see them before introductions, attitude, appearance, mannerism, want, secret, rumors and notes. Merchants sell from the item library.

**Player screen.**

- **Player screen ↗** opens a second window with only what players may see: the map under fog, the party, creatures in sight, places they've found, and NPCs by description until introduced. It follows the DM window over a same-browser BroadcastChannel. **Preview as players** shows the same view in the DM window.
- Instructions live in tooltips and the **How to use** dialog (shown on first visit, then from **?**).

## Not built yet

MVP gaps from the spec:

- **Map editor and undo/redo for edits.** There are no draw or erase tools; Undo only covers token moves.
- **Fog brush.** Fog is line-of-sight only, plus whole-map Reveal and Re-shroud. There is no brush to reveal or hide an area by hand.
- **Image export** of a map (PNG).
- **Player-safe export.** Export writes the full campaign, DM notes included. The Player screen is player-safe, but there is no player-safe file.
- **Multi-floor dungeons.** Dungeons have entrance and exit stairs, but they don't lead to another level.

Roadmap after the MVP gaps: NPC routines and the world clock (`Npc.schedule` and `Campaign.clock` exist but nothing acts on them), taking gold when buying, per-campaign libraries, importing monster stats into the private Creature library, and an SRD bestiary. Hosting is deferred.

## Rules assistance (D&D 2024)

Movement previews follow the 2024 grid rules, and every preview can list its assumptions (`describeAssumptions`):

- 5-ft squares; Speed is spent in 5-ft steps.
- Diagonals cost the same as orthogonal squares by default; an optional 5/10 alternating variant is a campaign setting.
- Difficult Terrain doubles the cost of entering a square.
- Diagonal moves can't cut the corner of a wall, obstacle, or closed door.
- Creatures can pass through allies, Tiny or Incapacitated creatures, or creatures two sizes larger/smaller. Non-ally, non-Tiny spaces count as Difficult Terrain, and a move can't end in an occupied space.
- Closed doors block previews by default (configurable); locked doors always block.
- Paths never route through pits/hazards, but a DM may choose one as a destination (flagged with a warning).
- Range is counted from a square adjacent to one creature to the other's space.

All checks are advisory and overridable. Rules live only in `src/core/rules/dnd2024.ts`; a future 2014 adapter would sit beside it rather than mixing editions.

## Generators

Every generator is seeded: the same seed, parameters and generator version always produce the same map. Bump the version constant whenever a change would alter the output for an existing seed. Saved campaigns are unaffected by version bumps, because saves keep the whole map.

| Generator | File | Version |
|---|---|---|
| Dungeons and caves | `src/core/generator/generate.ts` | `GENERATOR_VERSION = 3` |
| Interiors | `src/core/generator/interior.ts` | `INTERIOR_VERSION = 3` |
| Towns, cities, forests, wilderness | `src/core/generator/outdoor.ts` | `OUTDOOR_VERSION = 2` |

`generateDungeon(seed, params)` pipeline: place room footprints → pick shapes → connect (minimum spanning tree plus loops) → route corridors by cost (reusing earlier passages, keeping clear of other rooms) → dead-end spurs → furnish (each piece rolled back if it would cut a room off) → walls → doors → stairs → validate.

Tests check generator invariants across 200 seeds, walk a Medium creature from the entrance to every room across 80 seeds of each theme, and check that every cave floor square is reachable.

## Project layout

| Path | What's there |
|---|---|
| `src/core/` | Pure TypeScript, no UI: `model/` (types, Zod schema, fog encoding), `rules/` (2024 adapter, pathfinding), `generator/`, `encounter/`, `loot/`, `library/`, `visibility/` (fog, line of sight), `world/` (places, NPCs, names), `rng.ts` |
| `src/campaign/` | Stocking new maps (`build.ts`), IndexedDB and export/import (`storage.ts`), campaign and new-map dialogs |
| `src/renderer/` | Canvas drawing: `ink.ts` (tiles, Ink and Color looks), `tileCache.ts`, `MapView.tsx`, tokens, places, fog |
| `src/player/` | Player screen window and its BroadcastChannel (player-safe data only) |
| `src/encounter/`, `src/world/`, `src/library/` | Side panels and dialogs |
| `src/App.tsx`, `src/HelpDialog.tsx` | App shell, toolbar, How to use |
| `scripts/` | Release helpers |

## Releasing

After a PR merges:

1. `npm run build:tester` runs `vite build --base ./` (relative paths, so `dist/` works from a file or a sub-path), then `scripts/build-single-file.py` inlines it into `Dungeon-Map-Generator-v<version>.html`, a single file testers open by double-clicking. Saves (IndexedDB), the Player screen and pop-ups all work from `file://` in Chrome. Testers keep their saves only if the new file sits in the same folder as the old one; otherwise Export from the old file and Import into the new one.

Bump `version` in `package.json` with each feature PR; the top bar shows it next to the tool name, with the build date.

## Content and licensing

This project bundles no book text, official art, or proprietary maps. Names, descriptions, traits and rumors are original writing. Monster stats a DM imports stay in the private in-browser Creature library and are never part of this repository.

Rules behavior is implemented from the System Reference Document 5.2.1 ("SRD 5.2.1") by Wizards of the Coast LLC, available at https://www.dndbeyond.com/srd. The SRD 5.2.1 is licensed under the Creative Commons Attribution 4.0 International License, available at https://creativecommons.org/licenses/by/4.0/legalcode.
