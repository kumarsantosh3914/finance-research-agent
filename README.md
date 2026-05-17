# Financial Researcher

A [CrewAI](https://crewai.com) crew that researches a company on the web and produces a structured financial report. Two agents work sequentially: a researcher gathers facts via search, then an analyst writes the final report.

## How it works

```
research_task (researcher + Serper)  →  analysis_task (analyst)  →  output/report.md
```

| Agent | Role | Tools |
|-------|------|-------|
| **researcher** | Senior Financial Researcher | [SerperDevTool](https://docs.crewai.com/concepts/tools) (web search) |
| **analyst** | Market Analyst & Report Writer | — |

The `{company}` input is interpolated into agent roles, goals, and task descriptions from YAML config.

## Requirements

- Python 3.10–3.13
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- API keys (see below)

## Setup

1. Clone the repo and enter the project directory.

2. Install dependencies:

```bash
uv sync
# or
crewai install
```

3. Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
MODEL=groq/llama-3.3-70b-versatile
```

| Variable | Purpose |
|----------|---------|
| `GROQ_API_KEY` | LLM calls via [Groq](https://console.groq.com) |
| `SERPER_API_KEY` | Web search via [Serper](https://serper.dev) |
| `MODEL` | Optional default model (agents also set `llm` in `agents.yaml`) |

> **Note:** Groq models require the `litellm` package, which is included in `pyproject.toml`.

## Running

From the project root:

```bash
crewai run
```

Or with uv directly:

```bash
uv run crewai run
```

By default, `main.py` researches **Anthropic**. The report is written to **`output/report.md`** and printed to the terminal.

### Change the target company

Edit `src/financial_researcher/main.py`:

```python
inputs = {
    'company': 'Tesla',  # or any company name
}
```

## Project structure

```
financial_researcher/
├── src/financial_researcher/
│   ├── config/
│   │   ├── agents.yaml      # Agent roles, goals, LLM
│   │   └── tasks.yaml       # Task descriptions & workflow
│   ├── crew.py              # Crew definition & tools
│   └── main.py              # Entry point & inputs
├── output/
│   └── report.md            # Generated report (gitignored)
├── knowledge/               # Optional knowledge sources
├── .env                     # API keys (not committed)
└── pyproject.toml
```

## Customization

- **`config/agents.yaml`** — Agent personas and LLM (`llm: groq/llama-3.3-70b-versatile` by default)
- **`config/tasks.yaml`** — Research scope, report sections, output path
- **`crew.py`** — Tools, `max_iter`, context-window settings
- **`main.py`** — Kickoff inputs (e.g. `company`)

To use a different LLM provider, update the `llm` field in `agents.yaml` (e.g. `openai/gpt-4o`) and set the matching API key in `.env`. See the [CrewAI LLM docs](https://docs.crewai.com/en/concepts/llms).

## Other commands

```bash
crewai test          # Evaluate crew performance
crewai train         # Train the crew
crewai replay        # Replay from a specific task
crewai log-tasks-outputs
```

## Resources

- [CrewAI documentation](https://docs.crewai.com)
- [CrewAI GitHub](https://github.com/crewAIInc/crewAI)
- [AGENTS.md](./AGENTS.md) — Patterns and conventions for AI assistants working on this repo
