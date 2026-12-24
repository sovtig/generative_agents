# Copilot instructions — Maximgrad on Smallville

This repository is `sovtig/generative_agents`: the Stanford Smallville /
generative_agents brain (memory stream, reflection, planning, observation)
with the Soviet Maximgrad town built on top. Read `docs/MAXIMGRAD.md`
before changing game behavior; it is the town truth.

## Non-negotiable rules

- Status is **shadow, NO GO** until Maxim confirms on his physical phone.
  Never claim a playable build from a mock or a static page; proof means
  this fork's own code running, with command output.
- Muse coin total is **432, conserved**. No minting, no other totals
  anywhere in code, docs, or examples.
- Lit seats are **6 / 101** (Kreml Maxima 3/22, Arkhiv Lomonosova 3/5,
  six districts dark). Shadow play never changes lit truth.
- 8 districts, 24 residents, Soviet Maximgrad theme. Generic fantasy
  styling is a QA bug. Palette: navy `#0B1D3A`, burgundy `#6E1423`,
  cream `#F3E5C3`, gold `#C9A227`, lit-window gold `#FFC95C`,
  sleeping blue `#16283F`.
- The town library is always the **Library of Methodius** in full, in
  Biblioteka Mefodiya, with shelved book objects. Canon labeled canon,
  drafts labeled draft; play never promotes a draft.
- Full day/night cycle. Buildings are solid footprints with doors and
  themed interiors on entry. No roof climbing, no floating;
  pathfinding is floor-plane only.
- Phone UX: calm, one opaque bottom dock only, no top-zone controls,
  touch targets at least 48px.

## Working in this repo

- Environment server (Django): `environment/frontend_server/`,
  run with `python manage.py runserver`.
- Simulation server: `reverie/backend_server/`, run with
  `python reverie.py`.
- Python 3.9 was the upstream tested version; dependencies are in
  `requirements.txt`.
- Secrets never enter the repo or chat. `reverie/backend_server/utils.py`
  holds local keys and stays uncommitted.
- Preserve unrelated work: check `git status` before editing, touch only
  the files your task needs, and never overwrite another lane's changes.
- Verify firsthand: run the code or test you changed and quote the real
  output. A dispatched or "running" claim is not a result.
- $0 constraint: no paid services, plans, or signups without Maxim's
  explicit ruling.
