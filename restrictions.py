from pathlib import Path

WORK_DIR = Path(__file__).resolve().parent / "codebase"

ALLOWED_CMDS = {
    # Python
    "python": ["-m", "-c", "*.py"],
    "pytest": [],
    "black": [],
    "ruff": [],
    "isort": [],

    # Node
    "npm": ["test", "run"],
    "pnpm": ["test"],
    "yarn": ["test"],
    "prettier": [],
    "eslint": []
}

RESTRICTED_CMD_OPERATORS = [

    "&&",
    "||",
    "|",
    ">",
    "<",
    ";",
    "$(",
    "`"
]