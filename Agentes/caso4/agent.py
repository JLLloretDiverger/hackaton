"""
Caso 4: Documentador Automático de Proyectos
Pipeline assembly — exposes `root_agent` following ADK conventions.

Pipeline:
    FileExplorer
        ↓  (writes all_files_content to session state)
    ParallelAgent
        ├── ArchitectureDocumenter  → architecture_doc
        ├── FlowDocumenter          → flow_doc
        ├── FunctionalityDocumenter → functionality_doc
        ├── ReadmeGenerator         → readme_doc
        └── CodeAuditor             → audit_doc
        ↓
    DocumentationSummary            → summary
"""

from google.adk.agents import ParallelAgent, SequentialAgent

from .agents import (
    architecture_agent,
    auditor_agent,
    file_explorer,
    flow_agent,
    functionality_agent,
    readme_agent,
    summary_agent,
)

# Run all documentation agents concurrently — they are fully independent
# and each reads from the shared `all_files_content` state key.
parallel_documentors = ParallelAgent(
    name="ParallelDocumentors",
    description="Runs all documentation agents concurrently.",
    sub_agents=[
        architecture_agent,
        flow_agent,
        functionality_agent,
        readme_agent,
        auditor_agent,
    ],
)

# Root pipeline — ADK convention: this module must expose `root_agent`
# so the pipeline works with both `adk web`/`adk run` and programmatic use.
root_agent = SequentialAgent(
    name="ProjectDocumentorPipeline",
    description=(
        "Automatically documents a software project: reads source files, "
        "then generates architecture, execution flows, functionalities, README, "
        "and a code audit report — all in parallel."
    ),
    sub_agents=[
        file_explorer,
        parallel_documentors,
        summary_agent,
    ],
)
