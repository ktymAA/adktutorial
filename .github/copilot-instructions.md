# Copilot / Agent Instructions for adktutorial

Purpose
- Short, actionable guidance for AI agents working on this repo: how the app is structured, how agents and tools are wired, and the exact patterns to follow for changes and debugging.

Big picture
- This is a small demo built on Google ADK showing an Agent/Runner pattern:
  - `main.py` creates an `InMemorySessionService`, constructs `Runner` objects (one per Agent), and drives interactions.
  - Agent definitions live in `debate_agent/agent.py` (name, model, description, instruction, and optional `sub_agents`).
  - Tools are plain Python functions in `debate_agent/tools.py` and return JSON-serializable dicts (status, report/error_message).

Key files & their roles
- `main.py` — simple runner example and event-handling pattern. Use this as the canonical way to call agents, iterate events, and detect final responses.
- `debate_agent/agent.py` — agent registry. Add new agents here (follow existing examples: `agree_agent`, `disagree_agent`, `judgement_agent`).
- `debate_agent/tools.py` — tool functions used by agents (e.g., `get_weather`). Keep return values JSON-safe and include a `status` key.
- `pyproject.toml` — dependencies and Python requirement (>=3.12). Key deps: `google-adk`, `litellm`, `python-dotenv`.

Concrete coding patterns to follow
- Agent creation
  - Use: Agent(name=..., model=..., description=..., instruction=..., sub_agents=[...])
  - Keep instruction text explicit about when to call sub-agents and what to do with their results (see `agree_agent` & `disagree_agent`).
  - Model constants are defined at top (`MODEL_GEMINI_2_0_FLASH`, `MODEL_GEMINI_2_5_FLASH`, ...).

- Tools
  - Accept primitive parameters and return JSON-serializable dicts. Example:
    - Success: `{"status": "success", "report": "..."}`
    - Error: `{"status": "error", "error_message": "..."}`
  - Log inside tools (e.g., `print(...)`) for easier debugging — this repo follows that pattern.

- Running agents & handling events (canonical pattern from `main.py`)

```python
content = types.Content(role='user', parts=[types.Part(text=query)])
async for event in runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content):
    if event.is_final_response():
        if event.content and event.content.parts:
            final_text = event.content.parts[0].text
        elif event.actions and event.actions.escalate:
            final_text = f"Agent escalated: {event.error_message or 'No specific message.'}"
        break
```

- Use `is_final_response()` to decide when to stop iterating events; inspect `event.content.parts[0].text` for the text reply.
- To debug inner events, temporarily enable the commented per-event print in `main.py` that outputs `event.author`, `type(event)`, `event.is_final_response()` and `event.content`.

Developer workflows & environment
- Install editable package: `pip install -e .` (or `python -m pip install -e .`) in a Python >=3.12 venv.
- Environment variables: Repo calls `load_dotenv()` in `main.py`, so put any local credentials or config in a `.env` file. Agents may require Google ADK credentials — verify local ADC or API keys when running.
- Run the demo: `python main.py` (will run an async conversation demo).

Project-specific conventions
- docstrings in `tools.py` are in English; inline comments may be Japanese — keep docstrings and external-facing documentation in English where appropriate.
- Tool functions return a `status` key and JSON-serializable payloads; callers rely on this shape.
- Agent `instruction` text can include operational rules (e.g., which sub-agent to call in which conditions); these are treated as authoritative for agent behavior.

What to watch for / gotchas
- There are no automated tests in the repo; rely on `main.py` for manual verification.
- Logging is set to `ERROR` in `main.py` — change `logging.basicConfig(level=logging.DEBUG)` to see more runtime diagnostics.
- `InMemorySessionService` is used in `main.py` (non-persistent). For multi-run persistence or concurrency testing, replace with a session service that persists state.

When you modify the code
- If you add agents: update `debate_agent/agent.py` and register runners in `main.py` (or add tests/examples that demonstrate new agents).
- If you add tools: keep return values JSON-safe, include clear docstrings, and add a small unit test (recommended) that asserts `status` and return shape.

If anything in these notes is unclear or you'd like more examples (tests, CI hooks, or a recommended .env template), ask and I'll iterate. Thanks! ✅