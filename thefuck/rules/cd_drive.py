# -*- encoding: utf-8 -*-
"""`cd D:\\projects` on another drive fails in cmd, `cd /d` fixes it.

cmd refuses to change both the drive and the directory at once, and prints
``The system cannot find the path specified.`` for a path on another drive.
"""
import os
import re

from thefuck.utils import for_app

DRIVE_RE = re.compile(r'^([a-zA-Z]):')
CD_RE = re.compile(r'^\s*(?:cd|chdir)\s+(?:"([^"]+)"|(\S+))', re.IGNORECASE)
WRONG_PATH = 'The system cannot find the path specified'


def _drive(path):
    found = DRIVE_RE.match(path)
    return found.group(1).lower() if found else None


def _get_path(command):
    found = CD_RE.match(command.script)
    if not found:
        return None
    return found.group(1) or found.group(2)


@for_app('cd', 'chdir')
def match(command):
    path = _get_path(command)
    if not path or WRONG_PATH not in command.output:
        return False

    current = _drive(os.getcwd())
    target = _drive(path)
    return bool(current and target and current != target)


def get_new_command(command):
    return 'cd /d {}'.format(_get_path(command))
