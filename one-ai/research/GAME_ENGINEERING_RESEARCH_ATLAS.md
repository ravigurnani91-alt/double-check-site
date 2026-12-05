# ONE AI — Game Engineering Research Atlas

**Purpose:** Build a lawful, evidence-based engineering reference for ONE AI: EARTH by studying public source code, peer-reviewed research, engine documentation, conference talks, and published postmortems.

**Scope honesty:** This is a curated research programme, not a claim to have decoded every game engine, proprietary studio codebase, thesis, or paper in the world. Private source code and copyrighted books/papers must not be copied. Extract ideas, cite sources, respect repository licences, and independently implement original systems.

## 1. Primary source-code laboratories

Study these as separate reference implementations; do not blindly combine their architectures.

| Project | What to inspect | Source / documentation |
|---|---|---|
| Godot | Scene tree, servers, rendering, physics, resources, import pipeline, editor | https://github.com/godotengine/godot ; https://docs.godotengine.org/en/stable/engine_details/architecture/godot_architecture_diagram.html |
| Open 3D Engine (O3DE) | Modular engine, Gems/plugins, asset pipeline, serialization, editor and runtime | https://github.com/o3de/o3de ; https://docs.o3de.org/docs/welcome-guide/key-concepts/ |
| Flax Engine | Modern C++/C# engine, editor, rendering, scripting and asset workflows | https://github.com/FlaxEngine/FlaxEngine |
| Bevy | ECS architecture, scheduling, rendering integration, data-oriented design | https://github.com/bevyengine/bevy |
| The Forge | Low-level cross-platform rendering, frame scheduling, GPU resource management | https://github.com/ConfettiFX/The-Forge |
| Wicked Engine | Rendering techniques, scene systems, animation and physics integration | https://github.com/turanszkij/WickedEngine |
| bgfx | Portable rendering abstraction and graphics backend design | https://github.com/bkaradzic/bgfx |
| Bullet Physics | Rigid-body dynamics, collision detection, constraints | https://github.com/bulletphysics/bullet3 |
| Jolt Physics | Modern physics engine architecture and performance-oriented simulation | https://github.com/jrouwe/JoltPhysics |
| Recast & Detour | Navmesh generation and runtime pathfinding | https://github.com/recastnavigation/recastnavigation |
| OpenAL Soft | Spatial audio and audio engine implementation | https://github.com/kcat/openal-soft |

**Access note:** Unreal Engine source access is governed by Epic's account and licence terms; do not scrape or redistribute it. Use official documentation and source access granted to the developer. Proprietary engines such as Frostbite, Decima, RE Engine, Snowdrop and Anvil are study targets only through public talks, papers and postmortems—not leaked code.

## 2. Research and thesis libraries

Search, classify and read papers relevant to the actual engineering problem. Prioritise original papers, author preprints, university repositories and conference proceedings.

- NVIDIA Research — Computer Graphics: https://research.nvidia.com/research-area/computer-graphics
- NVIDIA Research — Real-Time Rendering: https://research.nvidia.com/research-area/real-time-rendering
- ACM SIGGRAPH: https://www.siggraph.org/
- ACM Transactions on Graphics: https://dl.acm.org/journal/tog
- IEEE Transactions on Visualization and Computer Graphics: https://www.computer.org/csdl/journal/tg
- Eurographics: https://www.eg.org/
- arXiv Computer Graphics: https://arxiv.org/archive/cs.GR
- arXiv Artificial Intelligence: https://arxiv.org/archive/cs.AI
- University of Tartu CGVR literature guide: https://cgvr.cs.ut.ee/literature/
- Real-Time Rendering resource site: https://www.realtimerendering.com/

For each paper/thesis record: title, authors, institution/conference, year, DOI or canonical URL, problem, method, assumptions, measured results, limitations, licence/access status, and ONE AI implementation relevance. Do not treat an abstract as a full-paper review.

## 3. Engineering domains to decode

1. Engine architecture: lifecycle, modules, ECS/object models, event systems, reflection, memory and job scheduling.
2. Rendering: GPU pipeline, PBR, shadows, GI, reflections, temporal reconstruction, LOD, occlusion/frustum culling, foliage, water, atmosphere.
3. World systems: large-world coordinates, world partition, streaming, terrain, roads, procedural generation, spatial databases and persistence.
4. Physics: broad/narrow phase, rigid bodies, vehicles, suspension, character controllers, cloth, destruction and determinism.
5. Animation: skeletal rigs, blend spaces, motion matching, IK, retargeting, facial animation and locomotion.
6. Game AI: perception, navigation, utility systems, behavior trees, GOAP, schedules, crowds, traffic, dialogue and agent memory.
7. Audio: spatialisation, occlusion, propagation, ambience, dynamic music systems and streaming.
8. Gameplay: input, camera, interaction, missions, inventory, combat, vehicles, save/load and simulation rules.
9. Networking: replication, prediction, rollback, authority, lag compensation, matchmaking, anti-cheat and server scaling.
10. Tools and content: import/cook pipeline, editors, build graph, version control, profiling, crash reporting and automation.
11. Performance: frame budgets, CPU/GPU profiling, memory budgets, streaming stalls, shader compilation and scalability.
12. Quality: automated tests, determinism, accessibility, localisation, security, platform compliance and release engineering.

## 4. Required research workflow

For every subsystem:
1. Define the player-facing requirement and measurable acceptance criteria.
2. Identify at least two public implementations and one primary research source where available.
3. Read architecture/docs first; inspect source entry points, call graph, data structures, tests and performance constraints.
4. Write an original plain-language explanation, diagrams, trade-offs and failure modes.
5. Build a tiny isolated experiment to validate the concept.
6. Benchmark on the actual target PC; record hardware, settings, frame time, memory and reproducible steps.
7. Implement only the design that fits ONE AI's scope, licence and performance budget.
8. Link the implementation to the research record and tests. Revisit when evidence changes.

## 5. ONE AI target architecture hypotheses

These are hypotheses to validate—not a final design:
- Engine foundation: keep the engine replaceable; build gameplay and simulation systems in clean modules.
- World: streamed regions with deterministic IDs, explicit persistence boundaries and data-driven content.
- Simulation: separate high-frequency player/vehicle physics from lower-frequency background population simulation.
- NPCs: layered AI—perception, intent, navigation, action, schedule, social state—with scalable simulation tiers.
- Vehicles: physically grounded vehicle dynamics with separate traffic control and presentation.
- Rendering: tiered quality, aggressive visibility management, LOD and streaming tuned to actual PC capability.
- Content: original or correctly licensed assets, source attribution and a machine-readable asset register.
- Validation: automated functional tests plus recorded visual/performance acceptance tests.

## 6. Immediate research priorities for the first playable vertical slice

P0:
- Character controller, camera and input.
- Vehicle physics and enter/exit interaction.
- Modular street/building kit and believable materials.
- Pedestrian locomotion, navmesh and simple traffic.
- Day/night lighting, sky, fog and audio.
- Region streaming and save/load.
- Profiling on the user's 16 GB Windows PC and exact GPU/VRAM.

P1:
- NPC schedules, perception and interaction.
- Interior streaming and reusable building layouts.
- Traffic signals, parking and pedestrian crossings.
- Weather, water, foliage and environmental simulation.

P2:
- Multiplayer, large-scale persistent simulation, advanced crowds, complex economy and creator tools.

## 7. Quality and legal gates

- No copying proprietary game source, leaked assets, decompiled code, or protected maps.
- No assuming a GitHub repository is permissively licensed; inspect LICENSE and asset-specific terms.
- Record attribution and licence obligations for every external asset and code dependency.
- Separate inspiration from implementation; write original code and original assets.
- No paid APIs, subscriptions, hosting or asset purchases without explicit user approval.
- Never claim an engine/source/thesis was fully analysed unless the specific files/pages were actually read.
- Every research note must distinguish verified facts, interpretation, and untested hypothesis.

## 8. Research tracking template

For each source, create a record with:
- Source ID / canonical URL
- Type: source code | official docs | paper | thesis | talk | postmortem
- Domain and subsystem
- Version / commit / publication date
- Licence and reuse constraints
- Files / chapters / pages inspected
- Key mechanisms and design rationale
- Trade-offs and failure cases
- Evidence and benchmarks
- ONE AI relevance and proposed experiment
- Status: queued | inspected | summarised | experiment built | adopted | rejected

**First deliverable:** a source-by-source annotated architecture map for Godot, O3DE, Flax and Bevy, followed by a comparative renderer/physics/AI systems report. Do not claim this deliverable is complete until those sources have actually been inspected.
