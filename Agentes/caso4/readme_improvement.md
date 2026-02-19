# Improvement Log — Documentador Automático de Proyectos

Record of every significant iteration made to this project during the hackathon,
with before/after comparisons and the reasoning behind each change.

---

## Iteration 1 — Initial Build

**Goal:** Get a working MVP as fast as possible.

**What was built:**
- Single `agent.py` file containing all 7 agents inline
- `tools.py` with `list_project_files` and `read_file_content`
- `main.py` with ADK Runner + InMemorySessionService
- Pipeline: `FileExplorer → ParallelAgent(5 docs) → Summary`

**Key problem found during testing:**
The event loop broke early. The first agent (`FileExplorer`) emitted `is_final_response()` and the loop `break`ed, so the parallel agents never ran and all output files were empty.

**Fix:** Remove the `break` from the event loop — consume **all** events so every sub-agent in the SequentialAgent completes.

```python
# Before — stopped after FileExplorer
async for event in runner.run_async(...):
    if event.is_final_response():
        print(event.content.parts[0].text)
        break  # ← killed the rest of the pipeline

# After — lets every agent finish
async for event in runner.run_async(...):
    if event.is_final_response():
        print(f"  ✔  [{event.author}] done")
    # no break
```

**Result:** 6/6 documents generated successfully on first full run.

---

## Iteration 2 — ADK Best-Practice Refactor

**Goal:** Follow Google ADK recommendations for multi-agent project structure and improve long-term maintainability.

**Changes:**

### File structure before
```
caso4/
├── __init__.py
├── agent.py        ← all 7 agents in one 150-line file
├── tools.py
└── main.py
```

### File structure after
```
caso4/
├── config.py       ← NEW: shared constants
├── tools.py
├── agent.py        ← now a thin assembler only
├── main.py
└── agents/         ← NEW subpackage
    ├── __init__.py
    ├── file_explorer.py
    ├── architecture.py
    ├── flows.py
    ├── functionality.py
    ├── readme.py
    ├── auditor.py
    └── summary.py
```

### `config.py` — single source of truth for constants

```python
# Before — state key strings duplicated across agent.py and main.py
output_key="architecture_doc"          # in agent.py
state.get("architecture_doc", "")      # in main.py  ← typo-prone

# After — one constant used everywhere
STATE_ARCHITECTURE = "architecture_doc"   # config.py
output_key=STATE_ARCHITECTURE             # agents/architecture.py
state.get(STATE_ARCHITECTURE, "")         # main.py
```

**Why it matters:** Any rename only requires changing one line. A typo in a string is a silent runtime bug; a typo in a constant name is a Python import error caught immediately.

### `agent.py` — thin assembler following ADK convention

ADK's `adk web` and `adk run` CLI tools look for `root_agent` in `agent.py`. Keeping this file as a pure assembler (imports + compose) means the project works with both the CLI and programmatic use.

```python
# agent.py now only does this:
from .agents import file_explorer, architecture_agent, ...

parallel_documentors = ParallelAgent(name="...", sub_agents=[...])
root_agent = SequentialAgent(name="...", sub_agents=[...])
```

---

## Iteration 3 — Cache / Skip Mechanism

**Goal:** Avoid redundant LLM calls when documentation already exists on disk.

**Problem:** Every run re-generated all 6 documents even if nothing changed, wasting tokens and time.

**Solution:** Two-part mechanism using ADK's `before_agent_callback`.

### Part 1 — Pre-populate session state from disk (`main.py`)

Before creating the runner, read any existing output files and load them into the session's initial state:

```python
initial_state = {}
for state_key, filename in STATE_TO_FILE.items():
    filepath = OUTPUT_DIR / filename
    if filepath.exists():
        initial_state[state_key] = filepath.read_text(encoding="utf-8")

await session_service.create_session(
    app_name=APP_NAME,
    user_id=USER_ID,
    session_id=SESSION_ID,
    state=initial_state,   # ← pre-loaded cache
)
```

### Part 2 — Skip callback on each agent (`agents/callbacks.py`)

```python
def make_cache_callback(output_key: str):
    def _skip_if_cached(callback_context: CallbackContext):
        if output_key in callback_context.state:
            cached = callback_context.state[output_key]
            return types.Content(role="model", parts=[types.Part(text=cached)])
        return None  # proceed normally
    return _skip_if_cached
```

Each agent receives `before_agent_callback=make_cache_callback(STATE_XXX)`.
When the callback returns `Content`, ADK skips the LLM call entirely and uses that content as the response.

### New `STATE_TO_FILE` mapping in `config.py`

```python
STATE_TO_FILE = {
    STATE_FILES_CONTENT:  ".files_cache",       # hidden — raw repo content
    STATE_ARCHITECTURE:   "ARCHITECTURE.md",
    STATE_FLOWS:          "FLOWS.md",
    STATE_FUNCTIONALITIES:"FUNCTIONALITIES.md",
    STATE_README:         "README_GENERATED.md",
    STATE_AUDIT:          "AUDIT.md",
    STATE_SUMMARY:        "SUMMARY.md",
}
```

The FileExplorer's output (all file contents) is also persisted to `.files_cache` so that even the file-reading step is skipped on subsequent runs.

### Result

| Run | LLM calls |
|-----|-----------|
| First run (nothing cached) | 7 (all agents) |
| Second run (all cached) | 0 |
| Partial run (e.g. only AUDIT.md deleted) | 1 (CodeAuditor only) |

---

## Iteration 4 — Prompt Token Optimisation

**Goal:** Minimise tokens consumed per run to win the competition's efficiency ranking.

**Approach:** Systematic reduction of every agent instruction to the minimum needed for correct output, without sacrificing document quality.

### Principles applied

| Principle | Example cut |
|-----------|-------------|
| Remove role preamble | ~~"You are a software architect."~~ |
| Remove section scaffolding phrase | ~~"Your document MUST contain all of the following sections:"~~ |
| Remove placeholder table rows | ~~`\| ... \| ... \|`~~ |
| Remove verbose output directive | ~~"Output ONLY the Markdown document. Start with..."~~ |
| Remove obvious section descriptions | ~~"What the project does and its purpose."~~ |
| Add `relative_files` to tool output | Eliminates 64-char absolute path prefix from every file label |

### Instruction token counts before vs after

| Agent | Before (tokens) | After (tokens) | Saved |
|-------|:-----------:|:----------:|:-----:|
| FileExplorer | ~130 | ~56 | ~74 |
| ArchitectureDocumenter | ~220 | ~76 | ~144 |
| FlowDocumenter | ~175 | ~64 | ~111 |
| FunctionalityDocumenter | ~225 | ~91 | ~134 |
| ReadmeGenerator | ~190 | ~60 | ~130 |
| CodeAuditor | ~240 | ~121 | ~119 |
| DocumentationSummary | ~88 | ~59 | ~29 |
| **Total instructions** | **~1268** | **~527** | **~741 (−58%)** |

### FileExplorer output format — 5× multiplier effect

The FileExplorer output (`all_files_content`) is injected into **5 parallel agents**. Reducing the format saves tokens × 5.

```
# Before — absolute path per file (64-char repo prefix each)
=== FILE: /home/joseluis/Documentos/hackaton/IA_READY_COURSE-practica2/src/ia_ready_course/app.py ===
<content>
=== END FILE ===

# After — relative path, compact markdown header
## src/ia_ready_course/app.py
<content>
```

Saved per file: ~80 chars. For 9 files × 5 agents = ~3600 chars ≈ **~700 tokens** per run.

### Tool change that enabled this

```python
# tools.py — list_project_files now returns relative paths too
relative = [str(Path(f).relative_to(repo)) for f in files]
return {
    "files": files,            # absolute — used by read_file_content
    "relative_files": relative, # relative — used for output labels
    ...
}
```

### Grand total savings

| Source | Tokens saved |
|--------|:-----------:|
| Instruction optimisation | ~741 |
| FileExplorer output format (× 5 agents) | ~700 |
| **Total per full run** | **~1441 (−73%)** |

### Example: architecture instruction before vs after

```
# Before (~220 tokens)
You are a software architect. Analyze the project files stored in
{all_files_content} and produce a comprehensive architecture document in Markdown.

Your document MUST contain all of the following sections:

# Architecture Documentation

## Project Overview
What the project does and its purpose.

## Tech Stack
| Layer | Technology |
|-------|-----------|
| ...   | ...       |
...
Output ONLY the Markdown document. Start with `# Architecture Documentation`.

# After (~76 tokens)
Analyze {all_files_content} and write this Markdown doc:

# Architecture Documentation
## Project Overview
## Tech Stack (table: Layer | Technology)
## Component Architecture (per-file responsibilities)
## Data Models (fields and types)
## Architecture Diagram (mermaid graph TD)
## External Dependencies
```

---

## Summary of all iterations

| # | Change | Impact |
|---|--------|--------|
| 1 | Fixed event loop `break` bug | Pipeline actually completes |
| 2 | Split into `agents/` subpackage + `config.py` | Maintainability, ADK compliance |
| 3 | Cache via `before_agent_callback` + state pre-load | 0 LLM calls on re-runs |
| 4 | Prompt token optimisation + relative paths in tool | −73% tokens per full run |
