"""ArchitectureDocumenter agent — generates software architecture documentation."""

from google.adk.agents import LlmAgent

from ..config import MODEL, STATE_ARCHITECTURE, STATE_FILES_CONTENT
from .callbacks import make_cache_callback

architecture_agent = LlmAgent(
    name="ArchitectureDocumenter",
    model=MODEL,
    description="Generates software architecture documentation from source code.",
    instruction=f"""Analyze {{{STATE_FILES_CONTENT}}} and write this Markdown doc:

# Architecture Documentation
## Project Overview
## Tech Stack (table: Layer | Technology)
## Component Architecture (per-file responsibilities)
## Data Models (fields and types)
## Architecture Diagram (mermaid graph TD)
## External Dependencies""",
    output_key=STATE_ARCHITECTURE,
    before_agent_callback=make_cache_callback(STATE_ARCHITECTURE),
)
