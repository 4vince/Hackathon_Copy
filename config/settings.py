"""

NOTE: This is a SHARED file across the team (thresholds, model names,
API keys all live here). The block below is ONLY the Local Model Ops
section — merge it into the existing settings.py rather than overwriting
the whole file, since your teammates (router/policy, Fireworks, eval)
will have their own entries here too.
"""

import os

# LOCAL MODEL OPS SECTION (owned by: Local Model Ops)

# The active local model. Override at runtime with:
#   export LOCAL_MODEL=qwen2.5:7b        (Linux/Mac/WSL)
#   $env:LOCAL_MODEL="qwen2.5:7b"        (Windows PowerShell)
# Falls back to this default if not set. On kickoff day, this is the
# ONE value that should need to change once the real model is revealed.
LOCAL_MODEL = os.environ.get("LOCAL_MODEL", "llama3.2:3b")


OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")

# Candidate shortlist — kept here so the whole team can see options
# at a glance, and the benchmark script iterates over these.
CANDIDATE_MODELS = [
    "llama3.2:1b",
    "llama3.2:3b",
    "qwen2.5:7b",
    "phi3.5:3.8b",
]

LOCAL_REQUEST_TIMEOUT_S = 60

# =============================================================
# (Other teammates' sections go here too, e.g.:)
#   - Escalation confidence threshold (owned by: Router/Policy)
#   - Fireworks API key / endpoint (owned by: Fireworks integration)
#   - Logging paths / eval config (owned by: Eval harness)
# =============================================================