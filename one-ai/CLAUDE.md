# ONE AI: EARTH — Claude Project Instructions

## Mission
Build ONE AI: EARTH as a serious, original, third-person open-world simulation. The goal is a believable, explorable living world—not a menu of tiny unrelated demos, a text-only mockup, or primitive geometric placeholders.

## Approved tools
Use only the already-installed Claude plugins:
- **Unreal Engine Skills** for Unreal Engine work when the Unreal Editor integration is actually available.
- **Superpowers** for disciplined planning, implementation, testing, and review.
- **Qlane** for browser-based QA of the web launcher and related web experiences.

Do not install more plugins. Do not use paid APIs, paid assets, subscriptions, or services. Total external spend must remain ₹0 unless the owner explicitly approves otherwise.

## Technology and asset rules
- Target Unreal Engine 5 only after checking the machine's exact GPU, VRAM, RAM, and free SSD space. The known machine is Windows 11, 16 GB RAM, NVIDIA GTX/RTX (exact model not yet confirmed).
- If UE5 is not viable on the machine, explain the measured blocker and propose the best free alternative before switching engines.
- Use original work and assets with clear free/commercial-use licensing. Record source and license for every third-party asset.
- Never use GTA source code, ripped assets, maps, logos, or proprietary content.
- Use OpenStreetMap/open geographic datasets only with required attribution and license compliance. Do not assume Google Maps APIs are free.
- No paid AI asset-generation APIs. Prefer Blender and properly licensed free assets.

## Quality bar
- Do not present primitive cubes, circles, capsule people, floating signs, or empty green terrain as a finished result.
- Do not make ten reskinned copies of the same game mechanic.
- Each milestone must run in the target engine, have a clear playable purpose, and be tested. If something is a blockout, label it honestly.
- Prioritize one polished vertical slice over a large list of shallow features.

## First milestone: prove the pipeline
1. Inspect this repository and preserve the existing Double Check site and all unrelated files.
2. Inspect the development PC and report exact hardware/software requirements before choosing UE5 settings.
3. Establish the game project in a dedicated game repository or clearly isolated directory; do not bloat the GitHub Pages website with engine binaries/assets.
4. Create a small but convincing playable city-street vertical slice: third-person movement, a detailed street, believable buildings/storefronts, one drivable vehicle, pedestrians with distinct animations, collision, lighting, and basic interaction.
5. Use free licensed assets where they materially improve visual quality; document every source.
6. Test in the engine and report what was actually run, what failed, and what remains.

## Collaboration and Git
- Treat GitHub as the shared source of truth.
- Work on a dedicated feature branch. Do not force-push, overwrite unrelated work, or commit secrets/binaries.
- Keep changes focused; open a pull request with screenshots/video, test evidence, asset licenses, and a concise change log.
- Do not claim a feature, integration, build, test, or deployment succeeded without direct evidence.

## Communication
The owner wants fast, concrete progress and plain language. Avoid long speculative roadmaps and repeated questions. Ask only for information that is genuinely blocking. Never claim that installing a plugin automatically connected Unreal Editor or GitHub; verify each integration first.
