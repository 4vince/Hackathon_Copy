"""(Eval teammate) Logs task_id, model used, tokens, confidence.

Structured logger that records every routing decision for later evaluation
and debugging.
"""

import json
import logging
from datetime import datetime, timezone
from pathlib import Path

from config.settings import LOG_FILE, LOG_LEVEL


class RouterLogger:
    """Logs routing decisions to both a file and the standard logging system."""

    def __init__(self, log_path: str = LOG_FILE, level: str = LOG_LEVEL) -> None:
        self.log_path = Path(log_path)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

        logging.basicConfig(
            level=getattr(logging, level.upper(), logging.INFO),
            format="%(asctime)s | %(levelname)-8s | %(message)s",
        )
        self._logger = logging.getLogger("router")

    def log_decision(
        self,
        task_id: str,
        model_used: str,
        tokens_used: int,
        confidence: float,
        escalated: bool,
        metadata: dict | None = None,
    ) -> None:
        """Record a single routing decision."""
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "task_id": task_id,
            "model_used": model_used,
            "tokens_used": tokens_used,
            "confidence": round(confidence, 4),
            "escalated": escalated,
            "metadata": metadata or {},
        }
        line = json.dumps(record)
        with self.log_path.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
        self._logger.info(
            "task=%-36s model=%-20s tokens=%-6d confidence=%.3f escalated=%s",
            task_id, model_used, tokens_used, confidence, escalated,
        )
