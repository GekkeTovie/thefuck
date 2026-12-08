import pytest
from thefuck.rules.python_on_windows import match, get_new_command
from thefuck.types import Command

not_recognized = ("'python' is not recognized as an internal or external "
                  "command,\noperable program or batch file.")


@pytest.fixture(autouse=True)
def which(mocker):
    def _which(program):
        return {'py': r'C:\Windows\py.exe'}.get(program)

    return mocker.patch('thefuck.rules.python_on_windows.which',
                        side_effect=_which)


@pytest.mark.parametrize('command', [
    Command('python script.py', not_recognized),
    Command('python3 script.py', not_recognized)])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    # A different error, so python probably did run.
    Command('python script.py', 'SyntaxError: invalid syntax'),
    # Already using the launcher.
    Command('py script.py', not_recognized),
    # Not a python invocation.
    Command('perl script.pl', not_recognized)])
def test_not_match(command):
    assert not match(command)


def test_get_new_command():
    assert get_new_command(Command('python script.py', not_recognized)) \
        == ['py script.py']
