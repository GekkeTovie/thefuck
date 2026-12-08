# -*- encoding: utf-8 -*-
"""On Windows `python` often isn't on PATH while the `py` launcher is."""
from thefuck.utils import which

NOT_RECOGNIZED = 'is not recognized as'


def match(command):
    parts = command.script_parts
    return (bool(parts)
            and parts[0] in ('python', 'python3')
            and NOT_RECOGNIZED in command.output
            and not which(parts[0])
            and bool(which('py')))


def get_new_command(command):
    return [command.script.replace(command.script_parts[0], 'py', 1)]
