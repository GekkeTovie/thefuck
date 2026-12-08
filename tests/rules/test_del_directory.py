import pytest
from thefuck.rules.del_directory import match, get_new_command
from thefuck.types import Command


@pytest.fixture(autouse=True)
def isdir(mocker):
    return mocker.patch('thefuck.rules.del_directory.os.path.isdir',
                        return_value=True)


@pytest.mark.parametrize('command', [
    Command('del build', 'Access is denied.'),
    Command('del /f build', 'Access is denied.'),
    Command('erase build', 'The directory name is invalid.')])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    # `del` did find something, so it wasn't a directory problem.
    Command('del build', 'Could Not Find C:\\build'),
    # Already the right command.
    Command('rmdir build', 'Access is denied.'),
    # Nothing to remove.
    Command('del /f', 'Access is denied.')])
def test_not_match(command):
    assert not match(command)


def test_not_match_a_file(isdir):
    isdir.return_value = False
    assert not match(Command('del a.txt', 'Access is denied.'))


def test_get_new_command():
    assert get_new_command(Command('del build', 'Access is denied.')) \
        == 'rmdir /s /q "build"'
