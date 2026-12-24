# Launch Smallville in Codespaces (Gemini key)

Fork of Stanford `joonspk-research/generative_agents`, patched to run on a
Gemini key through Google's OpenAI-compatible endpoint. No key is stored in
this repo, ever.

## 1. Add your Gemini key as a Codespaces secret (your tap, once)
1. GitHub → your profile picture → **Settings** → **Codespaces** (left sidebar).
2. Under **Codespaces secrets** → **New secret**.
3. Name: `GEMINI_API_KEY` — Value: paste your Gemini API key.
4. Repository access: select `sovtig/generative_agents`. Save.
Never paste the key into a file, commit, or chat.

## 2. Open the Codespace
Repo page → green **Code** button → **Codespaces** tab → **+** (Create
codespace on main). First build installs `requirements.txt` automatically
(old pins; if a package fails on Python 3.11, note which one — that is the
known risk in this 2023 codebase, not your key).

## 3. Start the town (two terminals)
Terminal 1 — environment (Django) server:
```
cd environment/frontend_server
python manage.py runserver
```
Terminal 2 — agent simulation server:
```
cd reverie/backend_server
python reverie.py
```
When reverie asks for a simulation name, start with the 3-agent town:
```
base_the_ville_isabella_maria_klaus
```
Then at its prompt type `run 10` to advance 10 steps (each step costs
Gemini free-tier quota — 3 agents first, not the 25-agent
`base_the_ville_n25`).

## 4. Watch it
Open the forwarded port 8000 preview (Codespaces pops it up, or Ports tab →
8000 → open in browser), then go to `/simulator_home` on that address.
You should see the Smallville map with Isabella, Maria, and Klaus moving.

## Model notes
- Default model `gemini-3.5-flash-lite` (free tier; `gemini-2.0-flash` was
  shut down 2026-06-01). Override: add a `GEMINI_MODEL` Codespaces secret.
- Embeddings: `gemini-embedding-001` at 1536 dimensions to match the stored
  simulation vectors. Override: `GEMINI_EMBEDDING_MODEL`.
- Free-tier rate limits are low (per project, per day). If agents stall with
  quota errors, that is the free tier ceiling, not a broken install.
