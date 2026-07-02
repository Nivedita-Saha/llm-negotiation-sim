# LLM Multi-Agent Negotiation Simulation

A local, free-to-run simulation of multi-agent negotiation using LLM-backed agents.
Built as portfolio evidence for research engineering roles involving AI-driven
multi-agent social simulations.

## Overview

Two (or more) agents, each with a distinct persona, negotiate over a scenario
across multiple rounds. Each agent maintains:

- **Memory** — a short-term log of recent exchanges, used to keep responses contextual.
- **Stance** — a score from 0 (rigid) to 1 (flexible) that shifts automatically
  based on the tone of the agent's own language, using lightweight keyword analysis.
- **Reputation** — each agent's running estimate of how flexible the *other*
  agent has become over the course of the negotiation.

All runs are logged to structured JSON (`logs/`), including per-round stance
values and final reputations, so simulation outcomes can be analysed
quantitatively rather than just read as transcripts.

## Example scenario

A forest landowner negotiates with a conservation officer over a proposed
200-hectare expansion of a nature reserve boundary — a stand-in for real-world
land-use / conservation policy negotiations.

## Architecture

agents/
agent.py          — Agent class: persona, memory, stance, LLM calls
scenarios/
negotiation.py     — NegotiationSimulation: runs rounds, logs transcript
tests/
test_agent.py       — unit tests for agent logic (no LLM calls, run instantly)
logs/                 — JSON transcripts from each run
test_agent.py         — example script showing a full negotiation run

## Requirements

- Python 3.12+
- [Ollama](https://ollama.com) installed and running locally
- The `llama3.2:3b` model pulled via `ollama pull llama3.2:3b`

No API key or paid service required — everything runs locally.

## How to run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# In a separate terminal:
ollama serve
ollama pull llama3.2:3b

# Then:
python3 test_agent.py
```

## Running tests

```bash
pytest tests/ -v
```

## What this demonstrates

- Structured LLM-agent design (persona, memory, evolving internal state)
- Multi-agent message-passing and simulation loop
- Reproducible, logged, analysable simulation output
- Unit-tested core logic, decoupled from LLM calls for fast, reliable testing
- Fully local, free-to-run — no paid API dependency

