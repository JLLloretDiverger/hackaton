"""FlowDocumenter agent — documents execution flows and data sequences."""

from google.adk.agents import LlmAgent

from ..config import MODEL, STATE_FILES_CONTENT, STATE_FLOWS
from .callbacks import make_cache_callback

flow_agent = LlmAgent(
    name="FlowDocumenter",
    model=MODEL,
    description="Documents execution flows and data sequences for a software project.",
    instruction=f"""Analyze {{{STATE_FILES_CONTENT}}} and write this Markdown doc:

# Execution Flows
## Application Startup
## Main Flows (one subsection per endpoint: input → processing → output)
## Sequence Diagram (mermaid sequenceDiagram)
## Flow Diagram (mermaid flowchart TD)""",
    output_key=STATE_FLOWS,
    before_agent_callback=make_cache_callback(STATE_FLOWS),
)
