"""Shared configuration for the project documentation pipeline."""

# Model used by all agents
MODEL = "gemini-2.0-flash"

# Session state keys — used as output_key values and in main.py reads.
# Centralised here to avoid typos between agent definitions and the runner.
STATE_FILES_CONTENT = "all_files_content"
STATE_ARCHITECTURE = "architecture_doc"
STATE_FLOWS = "flow_doc"
STATE_FUNCTIONALITIES = "functionality_doc"
STATE_README = "readme_doc"
STATE_AUDIT = "audit_doc"
STATE_SUMMARY = "summary"

# Maps every state key to the file where its content is persisted on disk.
# main.py uses this to pre-populate session state from existing files so
# agents whose output already exists are skipped automatically.
# Keys starting with "." are internal cache files, not final documentation.
STATE_TO_FILE: dict[str, str] = {
    STATE_FILES_CONTENT: ".files_cache",       # raw repo content — hidden cache
    STATE_ARCHITECTURE:  "ARCHITECTURE.md",
    STATE_FLOWS:         "FLOWS.md",
    STATE_FUNCTIONALITIES: "FUNCTIONALITIES.md",
    STATE_README:        "README_GENERATED.md",
    STATE_AUDIT:         "AUDIT.md",
    STATE_SUMMARY:       "SUMMARY.md",
}
