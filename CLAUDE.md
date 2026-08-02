# subagent-orchestrator - AI Agent Guidelines

## Agent Context
If a user asks you to add new features to this orchestrator:
1. Ensure SQLite database connections are always closed or managed with context managers.
2. Maintain strict separation of concerns: `core.py` handles LLM interactions (via litellm), `memory.py` handles the database.
