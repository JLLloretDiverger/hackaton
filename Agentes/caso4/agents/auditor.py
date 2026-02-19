"""CodeAuditor agent — audits code quality, security, and technical debt."""

from google.adk.agents import LlmAgent

from ..config import MODEL, STATE_AUDIT, STATE_FILES_CONTENT
from .callbacks import make_cache_callback

auditor_agent = LlmAgent(
    name="CodeAuditor",
    model=MODEL,
    description="Audits code quality, security vulnerabilities, and technical debt.",
    instruction=f"""Analyze {{{STATE_FILES_CONTENT}}} and write this Markdown doc:

# Code Audit Report
## Code Quality Issues (table: File | Issue | Severity | Recommendation)
## Security Vulnerabilities (table: Vulnerability | Location | Risk | Mitigation)
## Improvement Recommendations (priority order)
## Technical Debt Score (table: Category | Score 1-10 | Notes; categories: Code Quality, Security, Test Coverage, Documentation, Maintainability, Overall; 1=excellent 10=critical)
## Summary (one paragraph)""",
    output_key=STATE_AUDIT,
    before_agent_callback=make_cache_callback(STATE_AUDIT),
)
