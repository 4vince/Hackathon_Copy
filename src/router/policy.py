"""Core escalation logic (threshold checks).

Determines whether a given task can be handled by the local (cheap) model
or must be escalated to the remote (expensive) model based on confidence
scores, token budgets, or explicit flags.
"""

from config.settings import CONFIDENCE_THRESHOLD, TOKEN_BUDGET_THRESHOLD


def should_escalate(
    confidence: float,
    estimated_tokens: int,
    force_remote: bool = False,
) -> bool:
    """Return True if the task must be routed to the remote model.

    Parameters
    ----------
    confidence : float
        Confidence score (0-1) from the local model's prediction.
    estimated_tokens : int
        Estimated token count for the input / expected output.
    force_remote : bool
        Hard override flag (e.g. from user or validator).

    Returns
    -------
    bool
        True when the task should go to the remote model.
    """
    if force_remote:
        return True
    if confidence < CONFIDENCE_THRESHOLD:
        return True
    if estimated_tokens > TOKEN_BUDGET_THRESHOLD:
        return True
    return False


def select_model(confidence: float, estimated_tokens: int, force_remote: bool = False) -> str:
    """Return the model name to use for this task."""
    if should_escalate(confidence, estimated_tokens, force_remote):
        from config.settings import REMOTE_MODEL_NAME
        return REMOTE_MODEL_NAME
    from config.settings import LOCAL_MODEL_NAME
    return LOCAL_MODEL_NAME
