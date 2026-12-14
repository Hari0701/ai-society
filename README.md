# AI Society

A game world where NPCs are run by AI agents with real memory and their own
agenda — not scripted dialogue trees. Phase 1 is one NPC who remembers how
you've treated her. The long-term goal is a believable small society where
NPCs react to each other, not just to the player (see [Roadmap](#roadmap)).

Grounded in real prior research — Stanford's
["Generative Agents: Interactive Simulacra of Human Behavior"](https://ar5iv.labs.arxiv.org/html/2304.03442)
proved LLM agents can form believable emergent social behavior in a simulated
town. Nobody has turned that into a genuinely well-designed, playable game —
that's this project.

## Architecture

Three agent roles coordinate on every interaction:

- **WorldState** — the single source of truth for what has happened. Nothing
  else is allowed to contradict it.
- **Director** — decides what's allowed to happen right now (new facts,
  reputation changes), grounded only in WorldState. NPCs can't invent
  world-changing facts on their own.
- **NPCAgent** — plays one character: persona + memory + the Director's
  ruling → an actual in-character line.

```
Player action → Director (rules on what happened, updates WorldState)
                   → NPCAgent (speaks in character, given the ruling)
                        → back to the player
```

## Stack

- **Godot 4** (GDScript), 2D for Phase 1 — real-time, exports to web/desktop,
  far lighter than Unreal for a solo build. 3D (via Blender-authored assets)
  is a later visual upgrade once the agent core is proven, not a Phase 1 risk.
- **Python/FastAPI** backend running the three agents via the Claude API.

## How to play / test it

You need two things running at once: the backend (the "brain") and the Godot
game (what you actually see and click around in).

**1. Backend:**

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-...        # your own key
uvicorn main:app --reload --port 8787
```

Check it's alive: `curl http://127.0.0.1:8787/health` → `{"ok":true}`

**2. Godot:**

- Install [Godot 4.3+](https://godotengine.org/download) (free).
- Open Godot → Import → select `godot/project.godot`.
- Press **F5** (or the Play button) to run.
- Walk the yellow square with arrow keys toward the purple square (Mara, the
  well-keeper). When "Press E to talk" appears, press **E**.
- Her reply comes from the backend live — try being rude, then walk away and
  come back and talk again: she should remember.
- `curl http://127.0.0.1:8787/world` any time to see the raw world state/facts
  the Director has recorded, for debugging.

No art assets yet — Phase 1 is colored rectangles on purpose, to prove the
agent loop before spending time on character art.

## Roadmap

- **Phase 1 (this)** — one bounded area, a couple of NPCs, real persistent
  consequences for the player's actions. Proves the Director/NPC/WorldState
  loop works.
- **Phase 2** — Director starts *inventing* new sub-plots/characters based on
  player behavior, not just reacting within a fixed scenario.
- **Phase 3 — the actual "AI society"** — NPCs interact with *each other*
  independently of the player: relationships, rumors, routines, factions
  emerging from agent behavior, not scripts. Good character design becomes
  essential here — players need to actually care who these people are.
- **Phase 4 (stretch)** — multiple players in the same AI-orchestrated world
  at once, agents reconciling several players' actions simultaneously.

Theme is intentionally decoupled from the engine: the orchestration core is
theme-agnostic, so a fantasy village and a modern small town can both be built
as separate "worlds" on top of it later.
