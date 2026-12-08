from thefuck.utils import for_app, get_close_matches, replace_command

CHOCO_COMMANDS = ['install', 'uninstall', 'upgrade', 'outdated', 'list',
                  'search', 'info', 'pack', 'push', 'apikey', 'config',
                  'features', 'source', 'sources', 'pin', 'rule', 'export',
                  'download', 'sync', 'optimize', 'help', 'template']


@for_app('choco', 'cinst', 'cup', 'cuninst')
def match(command):
    parts = command.script_parts
    if len(parts) < 2 or parts[1].startswith('-'):
        # `cinst`/`cup`/`cuninst` are shorthands where the package comes next.
        return False
    return (parts[1] not in CHOCO_COMMANDS
            and bool(get_close_matches(parts[1], CHOCO_COMMANDS, cutoff=0.6)))


def get_new_command(command):
    return replace_command(command, command.script_parts[1], CHOCO_COMMANDS)
