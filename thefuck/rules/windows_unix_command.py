# -*- encoding: utf-8 -*-
"""Maps a Unix command that `cmd` doesn't know to its builtin equivalent.

`cmd` reports ``'ls' is not recognized as an internal or external command``.
`dir`, `copy` and friends are builtins, so they never show up on `PATH` and the
generic `no_command` rule can't suggest them.
"""
UNIX_TO_CMD = {
    'ls': 'dir',
    'cp': 'copy',
    'mv': 'move',
    'rm': 'del',
    'cat': 'type',
    'clear': 'cls',
    'pwd': 'cd',
    'grep': 'findstr',
}

NOT_RECOGNIZED = 'is not recognized as an internal or external command'


def match(command):
    parts = command.script_parts
    return (NOT_RECOGNIZED in command.output
            and parts
            and parts[0] in UNIX_TO_CMD
            # Flags differ between the two worlds (`ls -la` isn't `dir -la`),
            # so only rewrite calls without them.
            and not any(part.startswith('-') for part in parts[1:]))


def get_new_command(command):
    binary = command.script_parts[0]
    return command.script.replace(binary, UNIX_TO_CMD[binary], 1)


# Run before `no_command`, which would otherwise suggest an unrelated binary.
priority = 500
