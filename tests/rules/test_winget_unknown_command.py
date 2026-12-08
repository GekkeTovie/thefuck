import pytest
from thefuck.rules.winget_unknown_command import match, get_new_command
from thefuck.types import Command


@pytest.mark.parametrize('command', [
    Command('winget instal vim', ''),
    Command('winget uninstal vim', ''),
    Command('winget upgrad vim', '')])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    Command('winget install vim', ''),
    Command('winget list', ''),
    Command('winget --version', ''),
    Command('winget', ''),
    Command('choco install vim', '')])
def test_not_match(command):
    assert not match(command)


@pytest.mark.parametrize('before, after', [
    ('winget instal vim', 'winget install vim'),
    ('winget upgrad vim', 'winget upgrade vim')])
def test_get_new_command(before, after):
    assert get_new_command(Command(before, ''))[0] == after
