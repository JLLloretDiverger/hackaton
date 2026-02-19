"""ReadmeGenerator agent — generates a complete, professional README.md."""

from google.adk.agents import LlmAgent

from ..config import MODEL, STATE_FILES_CONTENT, STATE_README
from .callbacks import make_cache_callback

readme_agent = LlmAgent(
    name="ReadmeGenerator",
    model=MODEL,
    description="Generates a complete, professional README.md for a software project.",
    instruction=f"""Analyze {{{STATE_FILES_CONTENT}}} and write a complete README.md with:
Title, one-line description, Features, Prerequisites, Installation, Configuration, Running, Usage (curl examples), Project Structure tree.
No Contributing or License sections.""",
    output_key=STATE_README,
    before_agent_callback=make_cache_callback(STATE_README),
)
