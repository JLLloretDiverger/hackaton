# Caso 4 — Documentador Automático de Proyectos

Multi-agent system built with **Google ADK** that reads a local code repository and automatically generates 6 documentation files.

## What it generates

| File | Content |
|------|---------|
| `ARCHITECTURE.md` | Tech stack, component responsibilities, Mermaid diagram |
| `FLOWS.md` | Execution flows, sequence and flow diagrams |
| `FUNCTIONALITIES.md` | Feature list, API reference, configuration table |
| `README_GENERATED.md` | Ready-to-use README for the analysed project |
| `AUDIT.md` | Code quality issues, security vulnerabilities, technical debt score |
| `SUMMARY.md` | One-page summary with debt score and critical findings |

## Requirements

- Python 3.10+
- A `.env` file at the repo root with `GOOGLE_API_KEY=...`

## Install dependencies (once)

```bash
pip3 install google-adk python-dotenv
```

## Run

```bash
cd ~/Documentos/hackaton/Agentes
python3 -m caso4.main
```

This documents `IA_READY_COURSE-practica2` by default. To document any other repo:

```bash
python3 -m caso4.main /absolute/path/to/repo
```

## Output

Results are written to `Agentes/caso4/output/`.

Re-running is instant — already-generated files are **skipped automatically** (no extra LLM calls). To regenerate everything from scratch:

```bash
rm -rf caso4/output/
python3 -m caso4.main
```

To regenerate only one document (e.g. the audit):

```bash
rm caso4/output/AUDIT.md
python3 -m caso4.main
```
