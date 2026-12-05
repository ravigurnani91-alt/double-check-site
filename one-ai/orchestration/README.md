# ONE AI orchestration bootstrap

## What is implemented now
- `offline_handoff_smoke_test.py` verifies a deterministic Architect → Implementer → Reviewer handoff.
- It uses only Python's standard library. No network, model, API key, cloud endpoint, or inference charge.
- This is an orchestration-contract smoke test, **not** proof that three LLM agents are connected.

## Microsoft Agent Framework
The selected framework is Microsoft's open-source Agent Framework for Python. Its official package supports Python 3.11+ on Windows and provides sequential, concurrent, group-chat, and handoff workflow patterns.

Official source and samples:
- https://github.com/microsoft/agent-framework
- https://github.com/microsoft/agent-framework/tree/main/python/samples/03-workflows/orchestrations

Do not install Azure/Foundry integrations or configure a hosted model for this zero-cost-first project. The next integration step is a local-only custom-executor workflow using `agent-framework-core`, after checking the PC's Python version and available disk space. No model-backed agent should be enabled until a genuinely local model is available and tested.

## Run the offline smoke test on Windows
From the repository root:

```powershell
py -3 one-ai/orchestration/offline_handoff_smoke_test.py
```

Expected final line: `OFFLINE HANDOFF SMOKE TEST: PASS`.

## Current limits
- GitHub ↔ Anthropic WIF token exchange: verified.
- Claude Code Action WIF configuration: present and matches Anthropic's published setup; an actual Claude run has not been triggered because it may incur inference charges.
- Microsoft Agent Framework: selected, not yet installed or runtime-tested on the user's PC.
- ChatGPT/Claude/Microsoft live LLM-to-LLM messaging: not yet connected.
