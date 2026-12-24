# Maximgrad on Smallville — new build

Status: **shadow, NO GO until Maxim confirms on his physical phone.**
Date: 2026-12-24

This fork is the new build: Stanford Smallville / generative_agents brain
(memory stream, reflection, planning, observation) with Maximgrad map, art,
and residents on top. The earlier Smallville — Maximgrad Space build is
paused untouched; nothing here replaces it without Maxim's ruling.

Source packet: CrewAI brain-mapping run, 2026-12-24 (Vera / Lev / Masha /
Kolya / Anya lanes), folded in below with corrections. Anya's verdict was
SHADOW_NO_GO. Nothing here is canon.

## Town truth (non-negotiable)

- Soviet Maximgrad theme. Generic fantasy look is a QA bug.
- 8 districts: Kreml Maxima, Arkhiv Lomonosova, Sklad Kutuzova,
  Kazarma Druzhiny, Biblioteka Mefodiya, Muzei Muzy, Zavod Lenina,
  Pogranichnaya Sluzhba.
- 24 residents across the 8 districts.
- Lit seats: **6 / 101** (Kreml Maxima 3/22, Arkhiv Lomonosova 3/5,
  six districts dark). Shadow play never changes lit truth.
- Muse coin: **432 total, conserved.** No minting, no invented totals.
  (One crew lane proposed a different coin total; it was rejected at the
  gate and must not be wired anywhere. 432 is the only number.)
- Palette: navy `#0B1D3A`, burgundy `#6E1423`, cream `#F3E5C3`,
  gold `#C9A227`, lit-window gold `#FFC95C`, sleeping blue `#16283F`.

## Brain mapping (Smallville architecture → Maximgrad)

Per resident, four modules hooked to the agent main loop:

- **MemoryStream** — observations stored with importance and recency;
  retrieval feeds planning and dialogue.
- **Observer** — perceives nearby residents, buildings, and events;
  hooked to map collision / location state.
- **Planner** — daily plan from retrieved memories; replans on
  observation. Morning plans, work hours, market, evening conversation,
  21:00 reflection, sleep, next-day replan.
- **Reflector** — periodic reflection over the memory stream, visible in
  the resident dossier (what happened vs. what the resident made of it).

Dossiers hold profile metadata (name, home district, work, goals,
memories, relationships, inventory, full conversation log) accessible to
the resident brain for dialogue generation.

## World rules

- Full day/night cycle with moving time; the economy runs on time.
  District light overlays follow the clock; lanterns only after dark.
- Buildings are solid ground-plane footprints with defined doors.
  Residents route on streets, enter through the door, and **every
  building opens to a themed interior on entry** (library shelves,
  archive stacks, barracks bunks, factory floor, Kreml hall, etc.).
- **No roof climbing, no floating.** Pathfinding is floor-plane only;
  roof-node traversal is explicitly false. A resident inside vanishes
  from the exterior and exits at the same door.
- Follow mode: gold ring, name label, trail; camera follows across
  districts; immediate stop is the default when position is unavailable
  (indoors), 2-second grace only as a labeled shadow challenger.

## Phone UX (calm, bottom-dock only)

- One opaque bottom dock, 120px, three zones: Utility / Primary /
  Communication. No top-zone controls (phone top strip is a dead zone).
- Touch targets at least 48px, 8px gaps; Next person / Stop following in
  a fixed bottom row that never moves when labels change.
- Visual feedback within 60ms; critical-button debounce 350ms.
- Speech bubbles fit above the dock: wrap, shift, flip, or hide; the
  line always remains in Conversations.
- Phone budget: 16.7ms frame, 250KB JS bundle, 64MB memory,
  300 DOM nodes, 50 draw calls, 60ms input latency.

## Acceptance criteria

1. Soviet Maximgrad theme throughout; 8 named districts; 24 residents.
2. Smallville brain present per resident: memory stream, reflection,
   planning, observation — visible in dossiers.
3. Day/night cycle drives light, routines, and economy timing.
4. Interiors open on entry; zero roof climbing / footprint violations.
5. Lit truth 6/101 and coin 432 conserved across days and save/load.
6. Bottom-dock-only controls, calm phone, targets and debounce as above.
7. NO GO until Maxim plays it on his physical phone and rules.

## Build lanes

- Arena AI and CrewAI build pieces; Muse wires and verifies firsthand.
- OpenClaw house lanes: Zarya local orchestration, Cyril watch, Noch
  night queue, Methodius archive, Aerith heal, Ultima shadow evolver.
- No Codespaces fight for Maxim: setup and secrets stay with Muse;
  keys never enter the repo or chat.
