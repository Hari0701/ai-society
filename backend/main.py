"""
AI Society — Phase 1 backend.

Three agent roles coordinate every time the player interacts with an NPC:

  WorldState  — the single source of truth for what has happened so far
                (facts, relationships, past interactions). Nothing else
                is allowed to contradict it.
  Director    — decides what this NPC is allowed to reveal/do right now,
                given the world state and what the player just did. Has
                final say; NPCs cannot invent world-changing facts on their own.
  NPCAgent    — plays one character: takes the Director's ruling plus its
                own persona/memory and produces the actual in-character line.

Run with: uvicorn main:app --reload --port 8787
"""
import os
import json
from dataclasses import dataclass, field
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import anthropic

MODEL = "claude-sonnet-5"
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

app = FastAPI(title="AI Society — Phase 1")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# World state: one in-memory world for Phase 1. A real build persists this.
# ---------------------------------------------------------------------------

@dataclass
class WorldState:
    facts: list[str] = field(default_factory=list)              # things that have happened
    player_reputation: dict[str, str] = field(default_factory=dict)  # npc_id -> short note

    def summary(self) -> str:
        facts = "\n".join(f"- {f}" for f in self.facts) or "(nothing has happened yet)"
        rep = "\n".join(f"- {k}: {v}" for k, v in self.player_reputation.items()) or "(no history with anyone yet)"
        return f"EVENTS SO FAR:\n{facts}\n\nPLAYER REPUTATION:\n{rep}"

    def record(self, fact: str):
        self.facts.append(fact)
        self.facts = self.facts[-50:]  # keep it bounded for Phase 1


WORLD = WorldState()

NPCS = {
    "mara": {
        "name": "Mara",
        "persona": (
            "Mara runs the village's only well. She is blunt, overworked, and "
            "doesn't trust strangers until they've proven useful. She remembers "
            "favors and slights specifically, not vaguely."
        ),
    },
}


# ---------------------------------------------------------------------------
# Agents
# ---------------------------------------------------------------------------

def call_claude(system: str, user: str) -> str:
    resp = client.messages.create(
        model=MODEL,
        max_tokens=400,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return resp.content[0].text.strip()


def director_rule(npc_id: str, player_action: str) -> dict[str, Any]:
    """Decide what's allowed to happen, as structured JSON. The Director
    owns world-state consistency; NPCs never invent facts directly."""
    system = (
        "You are the Director of a small simulated village. You keep the world "
        "internally consistent. Given the world state and what the player just "
        "did to one NPC, decide: (1) a one-line factual outcome to record, if "
        "any meaningful thing happened, (2) whether the NPC's reputation of the "
        "player should change and to what, (3) a short instruction for the NPC's "
        "own agent about what tone/stance to take, grounded only in what's true "
        "so far. Reply with ONLY compact JSON: "
        '{"new_fact": str|null, "reputation_update": str|null, "npc_instruction": str}'
    )
    user = f"{WORLD.summary()}\n\nNPC: {NPCS[npc_id]['name']}\nPlayer action: {player_action}"
    raw = call_claude(system, user)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"new_fact": None, "reputation_update": None, "npc_instruction": "Respond naturally and in character."}


def npc_speak(npc_id: str, player_action: str, instruction: str) -> str:
    npc = NPCS[npc_id]
    system = (
        f"You play {npc['name']} in a small simulated village. Persona: {npc['persona']} "
        "Speak only as this character, in 1-3 short sentences — this is a game, not an essay. "
        "Never break character, never mention being an AI."
    )
    user = (
        f"{WORLD.summary()}\n\nThe player just did: {player_action}\n"
        f"Director's instruction for this reply: {instruction}\n\nYour line:"
    )
    return call_claude(system, user)


# ---------------------------------------------------------------------------
# API
# ---------------------------------------------------------------------------

class InteractRequest(BaseModel):
    npc_id: str
    player_action: str


class InteractResponse(BaseModel):
    npc_line: str
    fact_recorded: str | None
    reputation: str | None


@app.post("/interact", response_model=InteractResponse)
def interact(req: InteractRequest):
    ruling = director_rule(req.npc_id, req.player_action)

    if ruling.get("new_fact"):
        WORLD.record(ruling["new_fact"])
    if ruling.get("reputation_update"):
        WORLD.player_reputation[req.npc_id] = ruling["reputation_update"]

    line = npc_speak(req.npc_id, req.player_action, ruling.get("npc_instruction", ""))

    return InteractResponse(
        npc_line=line,
        fact_recorded=ruling.get("new_fact"),
        reputation=ruling.get("reputation_update"),
    )


@app.get("/world")
def get_world():
    return {"facts": WORLD.facts, "reputation": WORLD.player_reputation}


@app.get("/health")
def health():
    return {"ok": True}
