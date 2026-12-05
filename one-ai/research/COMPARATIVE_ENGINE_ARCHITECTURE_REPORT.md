# ONE AI: EARTH — Comparative Game-Engine Architecture Report
**Research status:** First-pass architecture study, 5 December 2026  
**Scope:** Godot, O3DE, Flax and Bevy  
**Evidence rule:** This report is based on the linked official architecture documentation and public repository structure. It is not a line-by-line audit of every source file, nor a benchmark on the target PC.

## Executive decision

Do not rewrite ONE AI's game in a new engine yet. Keep the current Godot project as the rapid playable-slice baseline while using this report to shape engine-independent systems and a fair engine evaluation. The user's machine is known only to have Windows 11, 16 GB RAM, SSD and an NVIDIA GTX/RTX-class GPU; exact GPU model, VRAM and free disk are unknown. No credible engine-performance decision can be made without those values and repeatable tests.

**Architecture to borrow, not copy:**
- Godot: explicit subsystem boundaries and the separation between high-level scene composition and lower-level servers.
- O3DE: modular feature packaging and dependency-aware inclusion of systems.
- Flax: clear separation between runtime engine, editor, tools, shaders and game scripting.
- Bevy: data-oriented ECS concepts and explicit scheduling/parallelism for large populations.

**Do not combine four complete engines.** Use one runtime engine and selectively implement compatible design principles in game code.

## 1. Godot — layered scene/server architecture

Official architecture: https://docs.godotengine.org/en/stable/engine_details/architecture/godot_architecture_diagram.html  
Architecture index: https://docs.godotengine.org/en/stable/engine_details/architecture/index.html  
Source repository: https://github.com/godotengine/godot

### Documented structure
Godot describes five major areas:
- **Scene layer** — high-level application/game composition; source tree: `scene/*`.
- **Server layer** — rendering, audio and physics subsystems; source tree: `servers/*`. Servers are singleton subsystems and use resource identifiers (RIDs) to refer to lower-level resources.
- **Drivers/platform** — graphics, audio and OS-specific implementations; source trees: `drivers/*` and `platform/*`.
- **Core** — object model, ClassDB, memory, containers, Variant, file I/O and shared utilities; source tree: `core/*`.
- **Main** — startup, shutdown and main-loop lifecycle; source tree: `main/*`.

### Engineering interpretation
This separation allows gameplay scenes to use high-level APIs without owning the implementation details of rendering, physics or audio. Server/resource handles provide a boundary between user-facing objects and backend resources.

### ONE AI applications
- Keep mission and interaction logic out of renderer-specific code.
- Make vehicle, pedestrian, audio and world systems communicate through stable interfaces.
- Treat streaming and persistence as separate services rather than embedding them in individual scene scripts.
- Use engine profiling and tests before moving performance-critical work into native code.

### Risks / questions to test
- A scene/node-heavy design can become difficult to scale if every distant pedestrian runs full per-frame logic.
- Measure scene instantiation, script cost, physics cost, draw calls and memory under realistic crowds.
- Confirm the chosen renderer and target hardware support the required visual quality.

### Inspection route
Start with the architecture diagram and architecture index. Then inspect the matching source directories: `main/`, `core/`, `scene/`, `servers/`, `drivers/`, `platform/`. Follow one concrete request from gameplay API to server and backend; do not infer implementation details from directory names alone.

## 2. O3DE — modular SDK and Gems

Official key concepts: https://docs.o3de.org/docs/welcome-guide/key-concepts/  
Programming guide: https://www.docs.o3de.org/docs/user-guide/programming/  
Core Gems: https://docs.o3de.org/docs/user-guide/gems/core-gems/  
Source repository: https://github.com/o3de/o3de

### Documented structure
O3DE organises much of its functionality as **Gems**. A project declares which Gems it needs; the build and asset systems include configured pieces. The programming guide identifies:
- `Code/` for C++ libraries and APIs.
- `Code/Framework/` for core framework modules.
- `Gems/` for feature modules and their source/build files.
- `Templates/` for project and Gem templates.

Its documented core module relationships include AzCore, AzFramework, AzGameFramework, AzToolsFramework and AZQtComponents. Atom is the modular real-time physically based renderer, itself exposed through Gem architecture.

### Engineering interpretation
O3DE makes feature ownership and dependency boundaries explicit. This is useful for a large game with world streaming, vehicles, AI, tools and content pipelines that should not all be tangled together.

### ONE AI applications
Use the Gem principle even if the game remains in another engine:
- `WorldStreaming`
- `TrafficSimulation`
- `PedestrianAI`
- `VehicleSimulation`
- `MissionRuntime`
- `Persistence`
- `WorldContentPipeline`

Each module should declare its inputs, outputs, dependencies, tests and owner. Avoid circular dependencies.

### Risks / questions to test
- Modular architecture does not make a project automatically lightweight; build tooling, asset processing and editor/runtime complexity still matter.
- Validate build time, editor responsiveness, package size and memory on the actual 16 GB PC before selecting O3DE as the production engine.

### Inspection route
Read the programming guide before browsing source. Trace one Gem from its descriptor/build configuration to component registration, runtime use and asset processing. Inspect Atom separately from the general framework; do not treat all Gems as runtime systems.

## 3. Flax — C++ runtime, C# editor and integrated gameplay API

Public source repository: https://github.com/FlaxEngine/FlaxEngine  
Official manual: https://docs.flaxengine.com/manual/index.html  
Engine API: https://docs.flaxengine.com/manual/scripting/engine-api.html  
Repository structure notes: https://github.com/FlaxEngine/FlaxEngine/blob/master/AGENTS.md

### Documented structure
The public repository describes a modern C++ and C# engine. Its repository map distinguishes:
- `Source/Engine/` — engine runtime and managed/runtime integration.
- `Source/Editor/` — editor code in C++ and C#.
- `Source/Tools/` — build system and developer tooling.
- `Source/Platforms/` — platform-specific code and dependencies.
- `Source/ThirdParty/` — third-party dependencies.
- `Source/Engine/Tests/` and build-tool tests — test locations.
- `Content/` and `Development/Scripts/` — engine/editor content and helper scripts.

Its gameplay API exposes areas including Content, Audio, Input, Level, Navigation, Physics, Renderer, Scripting and Time. The manual documents C++, C# and visual scripting.

### Engineering interpretation
The runtime/editor/tools separation is a useful production boundary. A game team needs more than runtime mechanics: it needs import, content management, editor tooling, build automation and tests.

### ONE AI applications
- Keep game-specific C# or gameplay code separate from engine modifications.
- Treat editor tooling and runtime features as separate deliverables.
- Use a clear asset import/validation pipeline and repeatable build process.
- Reuse the pattern of explicit APIs for navigation, physics, rendering and content.

### Licence caution
The repository states that use is governed by the Flax Engine EULA. Public source availability is not the same as a permissive open-source licence. Review the current EULA and every dependency's licence before adoption or redistribution. Do not copy code into ONE AI merely because it is visible.

### Risks / questions to test
- Verify current EULA terms, platform coverage and project export constraints.
- Benchmark editor and runtime memory, build requirements and target GPU performance.
- Verify which source/platform pieces are unavailable or NDA-protected.

## 4. Bevy — data-oriented ECS and scheduled systems

ECS guide: https://bevy.org/learn/quick-start/getting-started/ecs/  
Example schedule guide: https://github.com/bevyengine/bevy/blob/main/examples/ecs/ecs_guide.rs  
Source repository: https://github.com/bevyengine/bevy

### Documented structure
Bevy's core application logic uses Entity Component System:
- **Entities** identify game-world things.
- **Components** hold data attached to entities.
- **Systems** operate on selected component data.
- **Schedules** define when systems run. The official example explains that systems can run in parallel when their data access permits it, and ordering constraints can be declared when needed.

### Engineering interpretation
ECS is particularly relevant when many entities share the same data-oriented operations. Explicit scheduling can help reason about dependencies and parallel execution. ECS is not automatically faster: poor component layout, excessive entity churn, expensive queries or contention can erase the benefit.

### ONE AI applications
Represent simulation state as data, for example:
- `Transform`, `Velocity`, `PedestrianState`, `Needs`, `Schedule`, `Perception`, `NavigationTarget`.
- Run nearby pedestrians at high fidelity and distant populations at lower update rates.
- Separate decision systems from movement/animation presentation.
- Use deterministic IDs and explicit persistence data for save/load.

### Risks / questions to test
- ECS changes the programming model; do not introduce a second ECS inside a Godot project without a measured need.
- Define clear ownership of mutable state and ordering constraints.
- Prototype a crowd workload and measure CPU time, allocations and update cost before choosing an ECS library or engine.

## 5. Cross-engine comparison

| Dimension | Godot | O3DE | Flax | Bevy |
|---|---|---|---|---|
| Main architectural idea | Scene + servers + platform layers | Modular SDK/Gems | Runtime/editor/tools separation | ECS + schedules |
| Primary implementation languages | C++ engine; GDScript/C# gameplay options | C++ and scripting/tool layers | C++ engine; C# editor/gameplay | Rust |
| Best lesson for ONE AI | Subsystem boundaries | Feature modularity | Production tooling separation | Scalable data-oriented simulation |
| Main evaluation risk | Scaling scene-heavy simulation | Project/editor/build overhead | EULA and platform terms | Ecosystem and Rust learning curve |
| Immediate role | Existing rapid prototype baseline | Architecture reference / candidate to benchmark | Architecture reference / candidate to benchmark | ECS research / focused experiments |

This table is a design comparison, not a performance ranking. No comparable benchmark has yet been run.

## 6. Proposed ONE AI architecture (engine-independent)

```text
ONE AI: EARTH
|
+-- Game Runtime
|   +-- Player & Camera
|   +-- Interaction / Missions
|   +-- Vehicles
|   +-- Pedestrians & Traffic
|   +-- World Simulation
|
+-- World Services
|   +-- Region Streaming
|   +-- Spatial Queries
|   +-- Navigation
|   +-- Time / Weather
|   +-- Persistence
|
+-- Content Pipeline
|   +-- Asset Registry + Licences
|   +-- Import / Validation
|   +-- LOD / Collision Generation
|   +-- Region Packaging
|
+-- AI Services
|   +-- Perception
|   +-- Decision / Schedules
|   +-- Navigation Intent
|   +-- Dialogue / Memory
|
+-- Quality & Operations
    +-- Automated Tests
    +-- Performance Budgets
    +-- Profiling / Telemetry
    +-- Build / Release
```

### Simulation tiers
1. **Tier A — player vicinity:** full animation, collision, perception and interaction.
2. **Tier B — visible district:** simplified movement, traffic rules and selected interactions.
3. **Tier C — distant region:** low-frequency statistical updates and persisted state.
4. **Tier D — unloaded region:** data-only state; no per-frame actors.

The distances and update frequencies must be measured and tuned, not guessed.

## 7. First experiments and acceptance criteria

| Experiment | Workload | Record | Pass condition |
|---|---|---|---|
| Player movement | Third-person traversal, slopes, stairs, collisions | Frame time, input latency, collision defects | No stuck states; consistent controls |
| Vehicle | Acceleration, braking, steering, suspension, collisions | Physics step time, stability, handling repeatability | Stable at target frame rate; no obvious jitter |
| Pedestrian crowd | 10 / 25 / 50 / 100 agents in a test district | CPU time, memory, update frequency | Graceful tiering; no frame-time spikes beyond agreed budget |
| Streaming | Move across adjacent world regions | Load stalls, memory, pop-in, persistence errors | No lost state; stalls within agreed budget |
| Rendering | Same scene, same camera, fixed settings | GPU frame time, CPU frame time, VRAM, draw calls | Stable target on actual hardware |
| Save/load | Change world state, unload, restart, reload | Data integrity, time, missing entities | State round-trips correctly |

**Performance budget must be declared after the GPU is identified.** A provisional 30 FPS target means a total frame budget of 33.3 ms; 60 FPS means 16.7 ms. These are arithmetic frame budgets, not claims that the current PC can meet them.

## 8. Next source-level inspection queue

This queue is deliberately specific. Each task must cite the exact files or documentation pages inspected and record what was not inspected.

1. Godot: follow one rendering path from high-level scene node through RenderingServer/RID to renderer backend; follow one physics body path through PhysicsServer to backend.
2. Godot: inspect scene instantiation and resource loading; identify where background streaming and resource lifetime are controlled.
3. O3DE: trace one Gem from descriptor and build metadata to component registration and runtime activation; separately trace Atom's render pipeline at a high level.
4. Flax: trace game module startup, actor/level lifecycle and one physics/navigation API call into native engine code; inspect editor/runtime boundary.
5. Bevy: inspect entity storage, query iteration, schedule execution and system access conflicts; prototype a crowd update workload.
6. Cross-engine: compare vehicle simulation, navigation and streaming approaches only where source/docs provide direct evidence.

## 9. What is not yet proven

- No full source tree has been exhaustively read.
- No thesis corpus has been exhaustively reviewed.
- No engine has been benchmarked on the user's exact PC.
- No engine switch is approved or justified by this report.
- No proprietary engine code has been accessed.
- No claim is made that these four engines represent every strong engine or every studio's internal technology.

## References

1. Godot architecture overview — https://docs.godotengine.org/en/stable/engine_details/architecture/godot_architecture_diagram.html
2. Godot architecture index — https://docs.godotengine.org/en/stable/engine_details/architecture/index.html
3. O3DE key concepts — https://docs.o3de.org/docs/welcome-guide/key-concepts/
4. O3DE programming guide — https://www.docs.o3de.org/docs/user-guide/programming/
5. O3DE core Gems — https://docs.o3de.org/docs/user-guide/gems/core-gems/
6. Flax source repository — https://github.com/FlaxEngine/FlaxEngine
7. Flax engine manual — https://docs.flaxengine.com/manual/index.html
8. Flax engine API — https://docs.flaxengine.com/manual/scripting/engine-api.html
9. Bevy ECS guide — https://bevy.org/learn/quick-start/getting-started/ecs/
10. Bevy ECS scheduling example — https://github.com/bevyengine/bevy/blob/main/examples/ecs/ecs_guide.rs
