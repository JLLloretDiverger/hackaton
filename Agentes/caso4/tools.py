"""File system tools for the project documentation agent."""

from pathlib import Path

SKIP_DIRS = {
    ".git", ".venv", "venv", "__pycache__", "node_modules",
    ".pytest_cache", "dist", "build", ".mypy_cache", ".tox",
}

SKIP_EXTENSIONS = {
    ".pyc", ".pyo", ".egg-info", ".db", ".sqlite", ".sqlite3",
    ".lock", ".png", ".jpg", ".jpeg", ".gif", ".ico", ".svg",
    ".woff", ".woff2", ".ttf", ".eot", ".zip", ".tar", ".gz",
}

SOURCE_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".go", ".rs",
    ".c", ".cpp", ".h", ".md", ".txt", ".toml", ".yaml", ".yml",
    ".json", ".cfg", ".ini", ".html", ".css", ".sh", ".env.example",
}

INCLUDE_NAMES = {".gitignore", "Dockerfile", ".env.example", "Makefile"}
SKIP_FILES = {"poetry.lock", "package-lock.json", "yarn.lock", "uv.lock"}


def list_project_files(repo_path: str) -> dict:
    """Lists all relevant source code and config files in a repository.

    Args:
        repo_path: Absolute path to the repository root directory.

    Returns:
        dict with 'status', 'files' (list of absolute paths), and 'total' count.
    """
    try:
        repo = Path(repo_path).resolve()
        if not repo.exists():
            return {"status": "error", "error_message": f"Path not found: {repo_path}"}
        if not repo.is_dir():
            return {"status": "error", "error_message": f"Not a directory: {repo_path}"}

        files = []
        for item in sorted(repo.rglob("*")):
            if not item.is_file():
                continue

            # Skip by directory
            rel_parts = item.relative_to(repo).parts
            if any(part in SKIP_DIRS or (part.startswith(".") and part not in INCLUDE_NAMES)
                   for part in rel_parts[:-1]):
                continue

            # Skip known lock/binary files
            if item.name in SKIP_FILES:
                continue

            ext = item.suffix.lower()
            if ext in SKIP_EXTENSIONS:
                continue

            if ext in SOURCE_EXTENSIONS or item.name in INCLUDE_NAMES:
                files.append(str(item))

        relative = [str(Path(f).relative_to(repo)) for f in files]
        return {"status": "success", "repo_path": str(repo), "files": files, "relative_files": relative, "total": len(files)}

    except Exception as e:
        return {"status": "error", "error_message": str(e)}


def read_file_content(file_path: str) -> dict:
    """Reads the text content of a single file.

    Args:
        file_path: Absolute path to the file.

    Returns:
        dict with 'status', 'content' (file text), and 'lines' count.
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return {"status": "error", "error_message": f"File not found: {file_path}"}
        if not path.is_file():
            return {"status": "error", "error_message": f"Not a file: {file_path}"}

        size = path.stat().st_size
        content = path.read_text(encoding="utf-8", errors="replace")

        if size > 100_000:
            content = content[:100_000] + "\n... [FILE TRUNCATED AT 100KB]"

        return {"status": "success", "file_path": str(path), "content": content, "lines": content.count("\n") + 1}

    except Exception as e:
        return {"status": "error", "error_message": str(e)}
