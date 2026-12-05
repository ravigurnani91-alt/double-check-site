# ONE AI — Shared AI Coordination

## Goal
Build ONE AI: EARTH as a serious, original, zero-budget-first open-world game and an independently extensible AI platform.

## Shared source of truth
- Repository: ravigurnani91-alt/double-check-site
- Project instructions: one-ai/CLAUDE.md
- Coordination issue: #1
- All implementation changes must use feature branches and pull requests. Preserve unrelated website files.

## Agent responsibilities
- ChatGPT: architecture, task definition, independent review, integration decisions.
- Claude Code: implementation, tests, technical investigation and pull requests when its GitHub runtime is authorised.
- Microsoft Agent Framework: evaluate as an open-source orchestration layer for specialist agents; do not introduce Azure-hosted services or paid endpoints.
- Local models (e.g. Phi): evaluate only where compatible with the user's Windows 11 PC and actual GPU/VRAM; do not assume hardware capability.
- GitHub: shared source of truth, issue/task queue, code review and CI.

## Non-negotiable constraints
1. ₹0 software/service/API/hosting spend unless the user explicitly approves it.
2. No secrets, API keys, OAuth tokens, or access tokens in source code, issues, logs, or chat.
3. Never make model/API calls in CI unless an approved budget and explicit authorisation exist.
4. Workload Identity Federation authentication success does not imply inference is free.
5. Do not claim two agents are connected until an end-to-end authorised run is demonstrated.
6. No paid Azure dependency. Prefer local execution and open-source components.
7. Do not add Apple App Attest integration unless an iOS app with confirmed Team ID and Bundle IDs is actually being built.

## Integration status (verified / not yet verified)
- GitHub repository access from ChatGPT: connected.
- Anthropic GitHub OIDC → Workload Identity token exchange: verified by workflow run #47518834243; auth-only, no Claude inference call.
- Claude Code GitHub Action execution: not yet verified. Existing workflow expects CLAUDE_CODE_OAUTH_TOKEN; WIF is not automatically wired into that action.
- Microsoft Agent Framework: selected; offline handoff contract smoke test passed in GitHub Actions run #47519471153. The actual framework package/runtime is not yet installed or tested on the user's PC.
- Local Phi model: not yet installed or benchmarked.
- ChatGPT ↔ Claude ↔ Microsoft live agent messaging: not yet implemented. Claude workflow was not invoked; the coordination issue comment did not trigger an inference run.

## Safe next implementation sequence
1. Auth-only WIF test passed; workflow is now manual-only (`workflow_dispatch`) to prevent unnecessary exchanges.
2. Official Anthropic setup docs confirm the Claude Code Action supports WIF inputs; repository workflow already contains them. Run it only after explicit approval of possible inference charges.
3. Keep Claude's `@claude` trigger gated; do not invoke model inference under the ₹0 constraint without explicit approval.
4. Offline handoff smoke test is committed under `one-ai/orchestration/`; it uses only Python standard library. Next: check Windows Python 3.11+ and install/test Microsoft Agent Framework core locally without a hosted model.
5. Demonstrate a complete, no-charge local orchestration test before claiming agents are connected.
6. Build the ONE AI: EARTH vertical slice only after the execution environment and toolchain are verified.

## Reporting format
For every integration, report: status (verified / blocked / not started), exact evidence, required user authorisation, and any possible cost. Never report planned work as completed.