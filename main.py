"""The orchestrator tying src/ modules together.

Entry point for the router system.  Accepts a task, evaluates it with
the local model, decides whether to escalate to the remote model, and
returns the final response.
"""

import argparse
import uuid

from config.settings import LOCAL_MODEL_NAME, REMOTE_MODEL_NAME
from src.models.local_client import LocalClient
from src.models.remote_client import RemoteClient
from src.router.policy import should_escalate, select_model
from src.utils.logger import RouterLogger

logger = RouterLogger()


def route_task(prompt: str, task_id: str | None = None) -> dict:
    """Route *prompt* through the local-or-remote decision system.

    Returns a dict with the final response, model used, and decision metadata.
    """
    tid = task_id or str(uuid.uuid4())

    # 1. Run the local model first
    local = LocalClient()
    raw_local = local.generate(prompt)
    local_response = local.extract_response_text(raw_local)
    confidence = local.estimate_confidence(local_response)

    # 2. Decide whether to escalate
    target = select_model(confidence, estimated_tokens=len(prompt.split()))
    escalated = target != LOCAL_MODEL_NAME

    if escalated:
        remote = RemoteClient()
        raw_remote = remote.generate(prompt)
        response_text = raw_remote.get("choices", [{}])[0].get("text", "")
        tokens_used = remote.total_tokens_used
        model_used = REMOTE_MODEL_NAME
    else:
        response_text = local_response
        tokens_used = raw_local.get("eval_count", 0)
        model_used = LOCAL_MODEL_NAME

    # 3. Log the decision
    logger.log_decision(
        task_id=tid,
        model_used=model_used,
        tokens_used=tokens_used,
        confidence=confidence,
        escalated=escalated,
    )

    return {
        "task_id": tid,
        "prompt": prompt,
        "response": response_text,
        "model_used": model_used,
        "confidence": confidence,
        "escalated": escalated,
        "tokens_used": tokens_used,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Router — decide local vs remote model.")
    parser.add_argument("prompt", nargs="?", help="The prompt to route.")
    parser.add_argument("--task-id", help="Optional explicit task identifier.")
    args = parser.parse_args()

    if args.prompt:
        result = route_task(args.prompt, task_id=args.task_id)
        print(f"\n── Result ──────────────────────────────────────")
        print(f"  Task ID:     {result['task_id']}")
        print(f"  Model used:  {result['model_used']}")
        print(f"  Confidence:  {result['confidence']:.3f}")
        print(f"  Escalated:   {result['escalated']}")
        print(f"  Tokens used: {result['tokens_used']}")
        print(f"  Response:    {result['response'][:200]}…")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
