<div align="center">

# 🧠 subagent-orchestrator

**Python library for creating agent operating systems with shared SQLite memory.**

[![PyPI version](https://badge.fury.io/py/subagent-orchestrator.svg)](https://badge.fury.io/py/subagent-orchestrator)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

<br/>

</div>

---

## ✨ Why this exists

When building complex agentic systems, you often need multiple specialized agents (e.g., a Researcher, a Coder, a Reviewer) to work together. Managing the context window and state between them is difficult. 

`subagent-orchestrator` solves this by giving all agents access to a synchronized, thread-safe SQLite memory space. They can read what others have done, and write their own findings seamlessly.

### Features
- 📂 **SQLite Backed:** Persistent, queryable memory out of the box.
- 🤝 **Multi-Agent Awareness:** Agents automatically see the names and roles of other agents who contributed to the memory.
- ⚡ **LiteLLM Powered:** Supports 100+ LLMs instantly.

---

## 🚀 Quickstart

### Install
```bash
pip install subagent-orchestrator
```

### Usage

```python
from orchestrator.core import Orchestrator

# Initialize the OS (memory backed by SQLite)
os = Orchestrator(memory_path="my_agents.db")

# Add agents
coder = os.add_agent("Coder", "You write Python code.", model="gpt-4o")
tester = os.add_agent("Tester", "You write tests for Python code.", model="claude-3-sonnet")

# Broadcast a task
responses = os.broadcast("Build a simple calculator.")

print(responses["Coder"])
print(responses["Tester"])
```

---

## 🤖 AI Agent Context

See [CLAUDE.md](CLAUDE.md) for contribution guidelines.

---

## 📄 License

MIT © Varun Ruhella. See [LICENSE](LICENSE) for details.
