import pytest
from thefuck.rules.choco_unknown_command import match, get_new_command
from thefuck.types import Command


@pytest.mark.parametrize('command', [
    Command('choco instal git', ''),
    Command('choco uninstal git', ''),
    Command('choco upgrad git', '')])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    Command('choco install git', ''),
    Command('choco list', ''),
    Command('cinst git', ''),
    Command('choco --version', ''),
    Command('winget instal git', '')])
def test_not_match(command):
    assert not match(command)


@pytest.mark.parametrize('before, after', [
    ('choco instal git', 'choco install git'),
    ('choco upgrad git', 'choco upgrade git')])
def test_get_new_command(before, after):
    assert get_new_command(Command(before, ''))[0] == after
