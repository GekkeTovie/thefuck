# -*- encoding: utf-8 -*-
"""cmd.exe support.

`cmd` has no functions, so there is nothing to hook into the session like the
bash `alias` or the PowerShell `function`. Instead the alias is a batch file
(``fuck.cmd``) that lives on ``PATH``: typing ``fuck`` runs it.

The previous command comes from ``doskey /history`` (the entries typed in this
console), and the corrected command is written to a temporary ``.cmd`` file and
executed with ``call``, which runs it inside the current console. That matters:
``cmd /c`` would run in a child process, so ``cd`` and ``set`` of the fixed
command would be lost.

``TF_PREV_COMMAND`` overrides the doskey lookup. It is used by the tests (a
non-interactive ``cmd`` has no doskey history) and lets the caller pass the
previous command explicitly.
"""
import os
from subprocess import Popen, PIPE

from ..utils import DEVNULL, get_alias, memoize
from .generic import Generic, ShellConfiguration


#: Commands that `cmd` handles itself, so they never show up on `PATH`.
BUILTIN_COMMANDS = [
    'assoc', 'call', 'cd', 'chdir', 'cls', 'color', 'copy', 'date', 'del',
    'dir', 'echo', 'endlocal', 'erase', 'exit', 'for', 'ftype', 'goto', 'if',
    'md', 'mkdir', 'mklink', 'move', 'path', 'pause', 'popd', 'prompt',
    'pushd', 'rd', 'rem', 'ren', 'rename', 'rmdir', 'set', 'setlocal',
    'shift', 'start', 'time', 'title', 'type', 'ver', 'verify', 'vol']


class Cmd(Generic):
    friendly_name = 'Cmd'
    uses_posix_shlex = False

    def app_alias(self, alias_name):
        return ('rem The Fuck for cmd.exe: keep fuck.cmd on your PATH, or run:\n'
                'doskey {0}=fuck.cmd $*\n').format(alias_name)

    def how_to_configure(self):
        return ShellConfiguration(
            content=u'doskey {0}=fuck.cmd $*'.format(get_alias()),
            path='your PATH (fuck.cmd)',
            reload='start a new cmd window',
            can_configure_automatically=False)

    def get_builtin_commands(self):
        return BUILTIN_COMMANDS

    def quote(self, s):
        return u'"{}"'.format(s)

    def get_command_runner(self, command):
        comspec = os.environ.get('COMSPEC') or 'cmd.exe'
        return [comspec, '/c', command], False

    @memoize
    def get_history(self):
        explicit = os.environ.get('TF_PREV_COMMAND')
        if explicit:
            return [explicit]

        try:
            proc = Popen(['doskey', '/history'], stdout=PIPE, stderr=DEVNULL)
        except OSError:
            return []

        output = proc.stdout.read().decode('utf-8', errors='replace')
        alias = get_alias()
        return [line.strip() for line in output.splitlines()
                if line.strip() and not line.strip().startswith(alias)]
