from langchain_core.tools import tool

import subprocess
import shlex
from restrictions import ALLOWED_CMDS, RESTRICTED_CMD_OPERATORS, WORK_DIR

@tool
def run_terminal_command(command: str) -> str:
    """
    Function to run any allowed terminal command.
    Allowed commands:
    # Python
    python: -m, -c, *.py;
    pytest;
    black;
    ruff;
    isort;

    # Node
    npm: test, run;
    pnpm: test;
    yarn: test;
    prettier;
    eslint

    Restricted operators:
    "&&", "||", "|", ">", "<", ";", "$(", "`"

    :prerequisite: the terminal command must not contain any restricted operators and
                   must be in the list of allowed commands

    :param dependency: The terminal command string to be executed
    :type dependency: str

    :return: Result of the terminal command being executed
    :rtype: str
    """
    cmd_args = shlex.split(command)

    if len(cmd_args) <= 0:
        raise ValueError("The terminal command given is invalid")

    cmd = cmd_args[0]
    args = cmd_args[1:]

    if cmd not in ALLOWED_CMDS:
        raise PermissionError(f"Command: {command} is not allowed to be executed")

    allowed_args = ALLOWED_CMDS[cmd]

    for arg in cmd_args:
        if arg.startswith("-"):
            if not any(arg.startswith(a) for a in allowed_args if a.startswith("-")):
                raise PermissionError(f"Flag '{arg}' not allowed")
        elif not any(
            a == "*" or arg == a or (a.startswith("*") and arg.endswith(a[1:]))
            for a in allowed_args
        ):
            raise PermissionError(f"Argument '{arg}' not allowed")

    for restr_op in RESTRICTED_CMD_OPERATORS:
        if restr_op in command:
            raise PermissionError(f"Operator '{restr_op}' not allowed")

    result = subprocess.run(
        cmd_args,
        cwd=WORK_DIR,
        capture_output=True,
        text=True,
        timeout=30,
    )

    return result.stdout + result.stderr


