import pytest
from thefuck.rules.cd_drive import match, get_new_command
from thefuck.types import Command

wrong_path = ('The system cannot find the path specified.\r\n'
              'The system cannot find the path specified.')


@pytest.fixture(autouse=True)
def cwd(mocker):
    mocker.patch('thefuck.rules.cd_drive.os.getcwd',
                 return_value=r'C:\Users\merlijn')


@pytest.mark.parametrize('command', [
    Command(r'cd D:\projects', wrong_path),
    Command(r'cd "D:\my projects"', wrong_path),
    Command(r'chdir E:\data', wrong_path)])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    # Same drive, so plain `cd` is enough.
    Command(r'cd C:\projects', wrong_path),
    # A relative path.
    Command(r'cd projects', wrong_path),
    # Different error.
    Command(r'cd D:\projects', 'Access is denied.'),
    # Not a cd at all.
    Command(r'dir D:\projects', wrong_path)])
def test_not_match(command):
    assert not match(command)


@pytest.mark.parametrize('before, after', [
    (r'cd D:\projects', r'cd /d D:\projects'),
    (r'cd "D:\my projects"', r'cd /d D:\my projects')])
def test_get_new_command(before, after):
    assert get_new_command(Command(before, wrong_path)) == after
