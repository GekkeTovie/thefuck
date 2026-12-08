# -*- encoding: utf-8 -*-
"""`del` refuses directories, `rmdir /s /q` removes them."""
import os

from thefuck.utils import for_app

DENIED = ['Access is denied', 'The directory name is invalid']


def _get_target(command):
    for part in reversed(command.script_parts[1:]):
        # `/f`, `/q`, ... are flags; the target is the last other argument.
        if not part.startswith('/'):
            return part.strip('"')


@for_app('del', 'erase')
def match(command):
    target = _get_target(command)
    return (bool(target)
            and any(error in command.output for error in DENIED)
            and os.path.isdir(target))


def get_new_command(command):
    return 'rmdir /s /q "{}"'.format(_get_target(command))
