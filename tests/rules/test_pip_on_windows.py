import pytest
from thefuck.rules.pip_on_windows import match, get_new_command
from thefuck.types import Command

not_recognized = ("'pip' is not recognized as an internal or external "
                  "command,\noperable program or batch file.")


@pytest.fixture(autouse=True)
def which(mocker):
    def _which(program):
        return {'py': r'C:\Windows\py.exe'}.get(program)

    return mocker.patch('thefuck.rules.pip_on_windows.which',
                        side_effect=_which)


@pytest.mark.parametrize('command', [
    Command('pip install requests', not_recognized),
    Command('pip3 install requests', not_recognized)])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    Command('pip install requests', 'ERROR: Could not find a version'),
    Command('py -m pip install requests', not_recognized),
    Command('npm install', not_recognized)])
def test_not_match(command):
    assert not match(command)


def test_get_new_command():
    assert get_new_command(Command('pip install requests', not_recognized)) \
        == ['py -m pip install requests']
