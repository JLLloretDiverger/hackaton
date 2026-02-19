"""DocumentationSummary agent — produces a concise summary of all generated docs."""

from google.adk.agents import LlmAgent

from ..config import MODEL, STATE_AUDIT, STATE_SUMMARY
from .callbacks import make_cache_callback

summary_agent = LlmAgent(
    name="DocumentationSummary",
    model=MODEL,
    description="Produces a concise summary of all generated project documentation.",
    instruction=f"""Write a max 15-line summary:
1. Confirm docs generated: Architecture, Flows, Functionalities, README, Audit.
2. Overall Technical Debt Score from {{{STATE_AUDIT}}}.
3. High-severity issues from {{{STATE_AUDIT}}}.
4. One-sentence project description.""",
    output_key=STATE_SUMMARY,
    before_agent_callback=make_cache_callback(STATE_SUMMARY),
)
