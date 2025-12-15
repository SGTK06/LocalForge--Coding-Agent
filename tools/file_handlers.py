from langchain_core.tools import tool

from restrictions import WORK_DIR

@tool
def read_code_file(path: str) -> str:
    """
    Read a file from the codebase.
    """
    full_path = (WORK_DIR / path).resolve()
    if not str(full_path).startswith(str(WORK_DIR.resolve())):
        raise PermissionError("Invalid path")
    return full_path.read_text()


@tool
def write_code_file(path: str, content: str) -> str:
    """
    Write a file to the codebase.
    """
    full_path = (WORK_DIR / path).resolve()
    if not str(full_path).startswith(str(WORK_DIR.resolve())):
        raise PermissionError("Invalid path")
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content)
    return "OK"

@tool
def list_code_files(path: str = ".") -> list[str]:
    """
    List the files in a directory.
    """
    full_path = (WORK_DIR / path).resolve()
    if not str(full_path).startswith(str(WORK_DIR.resolve())):
        raise PermissionError("Invalid path")
    files = []
    for p in full_path.rglob("*"):
        files.append(str(p.relative_to(WORK_DIR)))
    return files
