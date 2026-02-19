"""FileExplorer agent — discovers and reads all source files in a repository."""

from google.adk.agents import LlmAgent

from ..config import MODEL, STATE_FILES_CONTENT
from ..tools import list_project_files, read_file_content
from .callbacks import make_cache_callback

file_explorer = LlmAgent(
    name="FileExplorer",
    model=MODEL,
    description="Discovers and reads all source files from a local code repository.",
    instruction="""1. list_project_files(repo_path from user message)
2. read_file_content(abs_path) for every file in 'files'
3. Output each file using 'relative_files' for the label:
## <relative_path>
<content>
No skipped files. No commentary.""",
    tools=[list_project_files, read_file_content],
    output_key=STATE_FILES_CONTENT,
    before_agent_callback=make_cache_callback(STATE_FILES_CONTENT),
)
