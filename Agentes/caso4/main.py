#!/usr/bin/env python3
"""
Caso 4: Documentador Automático de Proyectos
Entry point — runs the documentation agent pipeline.

Usage:
    python -m caso4.main                       # documents IA_READY_COURSE-practica2
    python -m caso4.main /path/to/other/repo   # documents any local repo
"""

import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# ── Environment setup (must happen before any google-adk import) ─────────────
_REPO_ROOT = Path(__file__).parent.parent.parent
load_dotenv(_REPO_ROOT / ".env")
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "FALSE")

# ── ADK imports ───────────────────────────────────────────────────────────────
from google.adk.runners import Runner  # noqa: E402
from google.adk.sessions import InMemorySessionService  # noqa: E402
from google.genai import types  # noqa: E402

from .agent import root_agent  # noqa: E402
from .config import (  # noqa: E402
    STATE_ARCHITECTURE,
    STATE_AUDIT,
    STATE_FILES_CONTENT,
    STATE_FLOWS,
    STATE_FUNCTIONALITIES,
    STATE_README,
    STATE_SUMMARY,
    STATE_TO_FILE,
)

# ── Constants ─────────────────────────────────────────────────────────────────
DEFAULT_REPO = str(_REPO_ROOT / "IA_READY_COURSE-practica2")
OUTPUT_DIR = Path(__file__).parent / "output"
APP_NAME = "project_documentor"
USER_ID = "hackathon_user"
SESSION_ID = "doc_session_001"


# ── Pipeline runner ───────────────────────────────────────────────────────────
async def run_documentation(repo_path: str) -> None:
    print(f"\n📂 Target repository: {repo_path}")
    print("=" * 60)

    OUTPUT_DIR.mkdir(exist_ok=True)

    # ── Load any previously generated outputs into session state ─────────────
    # Each agent has a before_agent_callback that checks its output_key in state.
    # If the key is already present (loaded from disk here), the agent skips its
    # LLM call entirely and returns the cached content instead.
    initial_state: dict[str, str] = {}
    cached_count = 0
    for state_key, filename in STATE_TO_FILE.items():
        filepath = OUTPUT_DIR / filename
        if filepath.exists():
            initial_state[state_key] = filepath.read_text(encoding="utf-8")
            cached_count += 1

    if cached_count:
        labels = [f for k, f in STATE_TO_FILE.items() if k in initial_state]
        print(f"\n📦 Found {cached_count} cached output(s): {', '.join(labels)}")
        print("   Agents with existing outputs will be skipped.\n")

    session_service = InMemorySessionService()
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
        state=initial_state,
    )

    runner = Runner(
        agent=root_agent,
        app_name=APP_NAME,
        session_service=session_service,
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text=f"Document the project at: {repo_path}")],
    )

    print("\n🤖 Pipeline: FileExplorer → ParallelDocumentors → Summary\n")

    # Consume ALL events — each sub-agent emits its own final response and we
    # must not break early or the SequentialAgent stops mid-pipeline.
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=message,
    ):
        author = getattr(event, "author", "") or ""

        if event.content and event.content.parts:
            for part in event.content.parts:
                if hasattr(part, "function_call") and part.function_call:
                    print(f"  🔧 [{author}] {part.function_call.name}()")

        if event.is_final_response():
            print(f"  ✔  [{author}] done")

    # ── Collect state and write output files ──────────────────────────────────
    final_session = await session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )
    state = final_session.state

    # Documentation files shown to the user
    doc_files = {
        "ARCHITECTURE.md":    state.get(STATE_ARCHITECTURE, ""),
        "FLOWS.md":           state.get(STATE_FLOWS, ""),
        "FUNCTIONALITIES.md": state.get(STATE_FUNCTIONALITIES, ""),
        "README_GENERATED.md":state.get(STATE_README, ""),
        "AUDIT.md":           state.get(STATE_AUDIT, ""),
        "SUMMARY.md":         state.get(STATE_SUMMARY, ""),
    }

    summary = state.get(STATE_SUMMARY, "")
    if summary:
        print(f"\n📋 Summary:\n{summary}\n")

    print(f"📝 Writing documentation to: {OUTPUT_DIR.resolve()}\n")
    written = 0
    for filename, content in doc_files.items():
        if content and content.strip():
            (OUTPUT_DIR / filename).write_text(content, encoding="utf-8")
            size_kb = len(content.encode()) / 1024
            print(f"  ✅ {filename} ({size_kb:.1f} KB)")
            written += 1
        else:
            print(f"  ⚠️  {filename} — empty, skipped")

    # Persist the raw file cache so FileExplorer can also be skipped next run
    files_cache = state.get(STATE_FILES_CONTENT, "")
    if files_cache:
        (OUTPUT_DIR / STATE_TO_FILE[STATE_FILES_CONTENT]).write_text(files_cache, encoding="utf-8")

    print(f"\n✨ Done! {written}/{len(doc_files)} documents generated.")
    print(f"📁 Output directory: {OUTPUT_DIR.resolve()}")


def main() -> None:
    repo_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_REPO
    asyncio.run(run_documentation(repo_path))


if __name__ == "__main__":
    main()
