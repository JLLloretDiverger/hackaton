"""FunctionalityDocumenter agent — describes all project features and functionalities."""

from google.adk.agents import LlmAgent

from ..config import MODEL, STATE_FILES_CONTENT, STATE_FUNCTIONALITIES
from .callbacks import make_cache_callback

functionality_agent = LlmAgent(
    name="FunctionalityDocumenter",
    model=MODEL,
    description="Describes all features and functionalities of a software project.",
    instruction=f"""Analyze {{{STATE_FILES_CONTENT}}} and write this Markdown doc:

# Project Functionalities
## Feature Overview (table: Feature | Description | Entry Point)
## Detailed Feature Descriptions (purpose, inputs, outputs, edge cases per feature)
## API Reference (table: Method | Endpoint | Auth | Request Body | Response)
## Configuration (table: Variable | Purpose | Default)""",
    output_key=STATE_FUNCTIONALITIES,
    before_agent_callback=make_cache_callback(STATE_FUNCTIONALITIES),
)
