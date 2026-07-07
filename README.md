# AMD Developer Hackathon — ACT II

## AI Router: Local ↔ Remote Model Escalation

A lightweight routing system that decides whether a task can be handled by a
cheap local model (Ollama) or must be escalated to a powerful remote model
(Fireworks AI) based on confidence scores, token budgets, and structural
validators.

## Project Structure

```
├── config/
│   └── settings.py          # Thresholds, model names, API keys
├── src/
│   ├── router/
│   │   ├── policy.py        # Escalation decision logic
│   │   └── validators.py    # Format / schema checks
│   ├── models/
│   │   ├── local_client.py  # Ollama connector
│   │   └── remote_client.py # Fireworks connector
│   └── utils/
│       └── logger.py        # Structured routing log
├── tests/
│   ├── test_router.py       # Unit tests
│   └── placeholder_tasks.json
├── main.py                  # CLI entry point
├── eval_harness.py          # Batch evaluation
├── Dockerfile
└── requirements.txt
```

## Quick Start

```bash
pip install -r requirements.txt

# Run a single task
python main.py "What is 2 + 2?"

# Run the evaluation harness
python eval_harness.py

# Run tests
pytest tests/
```

## Environment Variables

| Variable              | Default                        | Description               |
|-----------------------|--------------------------------|---------------------------|
| `LOCAL_MODEL_NAME`    | `llama3.2:1b`                  | Ollama model tag          |
| `REMOTE_MODEL_NAME`   | `...fireworks-llama-v3p2-90b` | Fireworks model ID        |
| `CONFIDENCE_THRESHOLD`| `0.7`                          | Min confidence for local  |
| `TOKEN_BUDGET_THRESHOLD` | `500`                       | Max tokens before escalate|
| `FIREWORKS_API_KEY`   | *(empty)*                      | API key for remote model  |
| `OLLAMA_BASE_URL`     | `http://localhost:11434`       | Ollama server URL         |
