import pytest
from thefuck.rules.windows_unix_command import match, get_new_command
from thefuck.types import Command

not_recognized = ("'ls' is not recognized as an internal or external command,\n"
                  "operable program or batch file.")


@pytest.mark.parametrize('script', [
    'ls',
    'ls src',
    'cp a.txt b.txt',
    'mv a.txt b.txt',
    'rm b.txt',
    'cat a.txt',
    'clear',
    'grep TODO a.txt'])
def test_match(script):
    assert match(Command(script, not_recognized))


@pytest.mark.parametrize('script, output', [
    # Flags mean different things in each world.
    ('ls -la', not_recognized),
    # A different shell, or a command cmd does know.
    ('ls', "'ls' is not recognized as the name of a cmdlet."),
    ('git stauts', not_recognized)])
def test_not_match(script, output):
    assert not match(Command(script, output))


@pytest.mark.parametrize('before, after', [
    ('ls', 'dir'),
    ('ls src', 'dir src'),
    ('cp a.txt b.txt', 'copy a.txt b.txt'),
    ('rm b.txt', 'del b.txt'),
    ('grep TODO a.txt', 'findstr TODO a.txt')])
def test_get_new_command(before, after):
    assert get_new_command(Command(before, not_recognized)) == after
