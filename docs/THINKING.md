# How we got here

A record of the reasoning behind this project, not just its current state —
so the "why" survives even as the code changes.

## Why this, not something else

We started broad: "AI orchestration," no scope. Ruled out several directions
along the way:

- **Lab/scientific-literature knowledge graphs** — a real gap, but a live
  market scan found it closing fast in 2026 (several products shipped
  similar "AI memory over lab data" tools this year), and academic labs are
  historically bad software buyers — weak path to visibility or revenue.
- **An OSS-maintainer-style agent (PR review / security patching)** — a
  genuinely good idea, but it overlapped with other, unrelated work already
  in progress elsewhere, so we deliberately picked something independent for
  this repo instead of duplicating that effort under a different name.
- **"Personal board of advisors" / negotiation simulator** — both scored
  well on real-world impact (multi-agent debate, decision support), but we
  picked this project instead because it was the more ambitious, more
  visually interesting build, with a validated research precedent to build
  on.

## Why a game, and why this kind

Landed on: AI agents running a game's characters, with the world actually
changing based on what the player does — not branching dialogue trees.

This is not a new idea — Stanford's 2023
["Generative Agents: Interactive Simulacra of Human Behavior"](https://ar5iv.labs.arxiv.org/html/2304.03442)
("Smallville") proved 25 LLM agents can form believable emergent social
behavior — relationships, routines, gossip, planning a party — none of it
scripted. Their 2025 follow-up scaled the idea to 1,000 agent personas for
social-science research. So the concept is validated; what doesn't exist is
a **genuinely well-designed, playable game** built on it. The research demos
are academic sandboxes, not games — that's the actual opening.

## Decisions made, and why

- **Visual, not text.** We checked: text-based "AI Dungeon Master" games are
  already saturated and popular — several open-source projects in that space
  have thousands of GitHub stars doing persistent-memory, multi-agent text
  game-mastering already. The *visual* version (a real game, not a chat
  window) is still thin — a couple of small Phaser/RPGJS experiments exist
  but nothing mature. Going visual avoids a crowded field and plays to a
  genuinely open niche.
- **Godot, not Unreal.** Unreal gives the best visuals but costs months
  before anything is playable, needs a packaged build (not a shareable
  link), and would burn most of the effort on engine mechanics rather than
  the actual hard part — the agent orchestration. Godot is free, lighter,
  still does real 3D later (via Blender-authored assets, glTF import), and
  exports to web — so Phase 1 stays fast and the project stays shareable.
- **Propose-only, inspectable state for anything that matters.** The
  Director can decide what *should* happen in the fiction, but the
  reasoning behind it should never be a black box: the world-state log is
  inspectable (`GET /world`), so what the agents decided and why is always
  checkable.
- **Theme-agnostic core.** The orchestration engine (Director / NPCAgent /
  WorldState) doesn't hardcode a setting. A fantasy village and a modern
  small town are both meant to run on the same core later, as separate
  "worlds" — picked both as eventual targets rather than committing to one
  now, since the interesting problem is the agent coordination, not the
  lore.

## The real differentiator, stated plainly

Not "AI NPCs" — that exists. Not "emergent agent society" — Stanford proved
that in a research sandbox. The actual target is: **a well-designed,
playable game, with real character design, built on top of a proven
research idea nobody has shipped as one.** Phase 3 (NPCs reacting to each
other, not just the player) is where that claim gets tested for real — see
[README.md](../README.md#roadmap) for the phased plan.

## Open questions, not yet decided

- Fantasy village vs. modern small town — deliberately deferred; core should
  support both.
- How character art gets made (Blender pipeline, style, who/what draws it)
  — not started; Phase 1 intentionally ships with placeholder rectangles so
  the agent loop gets proven before any art investment.
- Cross-session world persistence (Phase 3) and multiplayer reconciliation
  (Phase 4, stretch) are named in the roadmap but not designed yet.
