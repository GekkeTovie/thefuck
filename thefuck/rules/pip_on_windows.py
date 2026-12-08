# -*- encoding: utf-8 -*-
"""`pip` isn't always on PATH on Windows, `py -m pip` always works."""
from thefuck.utils import which

NOT_RECOGNIZED = 'is not recognized as'


def match(command):
    parts = command.script_parts
    return (bool(parts)
            and parts[0] in ('pip', 'pip3')
            and NOT_RECOGNIZED in command.output
            and not which(parts[0])
            and bool(which('py')))


def get_new_command(command):
    return [command.script.replace(command.script_parts[0], 'py -m pip', 1)]
