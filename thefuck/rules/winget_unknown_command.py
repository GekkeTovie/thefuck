from thefuck.utils import for_app, get_close_matches, replace_command

WINGET_COMMANDS = ['install', 'uninstall', 'upgrade', 'search', 'list', 'show',
                   'source', 'export', 'import', 'hash', 'validate', 'settings',
                   'features', 'pin', 'download', 'configure']


@for_app('winget')
def match(command):
    parts = command.script_parts
    return (len(parts) > 1
            and not parts[1].startswith('-')
            and parts[1] not in WINGET_COMMANDS
            and bool(get_close_matches(parts[1], WINGET_COMMANDS, cutoff=0.6)))


def get_new_command(command):
    return replace_command(command, command.script_parts[1], WINGET_COMMANDS)
