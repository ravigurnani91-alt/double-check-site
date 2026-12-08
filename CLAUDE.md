# DoubleCheck — Claude Code Engineering Brief

## Product mission
Build DoubleCheck as one cohesive browser platform with a single homepage containing:
1. Arcade: distinct, genuinely playable games.
2. Community: player profiles, public/game chat, friend requests and party invites.
3. Discover: optional social discovery; romantic matching is strictly 18+ only.
4. Shop: five relevant gaming/creator gear categories with the approved Amazon Associates tracking tag `vridhiink-21`.

## Navigation requirements
- The homepage is the primary platform hub. Do not split the platform into unrelated microsites.
- Every game page must link back to the homepage and recommend at least two other playable games.
- Use consistent DoubleCheck visual identity and responsive mobile-first layout.
- Clearly label features that are planned or unavailable. Never make a static mockup look like a live service.

## Safety and privacy
- General games must not be blocked behind dating age gates.
- Romantic matching and dating features must be 18+ with age assurance, moderation, report/block controls, privacy-by-default and safeguards against harassment and impersonation.
- Do not build sexual content or adult discovery for minors.
- Minimize personal data collection; do not expose emails or private contact details in public profiles.
- Add spam controls and rate limits before enabling live chat.

## Engineering quality
- Use accessible semantic HTML, keyboard/touch controls, responsive layouts and lightweight assets.
- Keep each game mechanic genuinely distinct; do not reskin one canvas ten times.
- Test actual game loops and all navigation links. Report bugs honestly.
- Track real game-start events and distinguish unique players from page views and bots.
- Keep performance and free-tier hosting constraints in mind. Do not add paid APIs or services without explicit approval.
- Preserve the old ingredient-check page at `/beauty.html` unless the owner explicitly asks to remove it.

## Claude's assignment boundaries
- Inspect the whole repository before edits.
- Work in a feature branch and open a pull request with a concise summary and test evidence.
- Do not merge or deploy production; the maintainer handles final approval.
- Do not modify GitHub Actions/workflow files unless the issue explicitly asks for it and the workflow permissions allow it.
- Do not claim a feature, integration, deployment or test succeeded without evidence.
