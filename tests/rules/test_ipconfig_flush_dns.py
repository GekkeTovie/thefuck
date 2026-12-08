import pytest
from thefuck.rules.ipconfig_flush_dns import match, get_new_command
from thefuck.types import Command

ping_error = ('Ping request could not find host example.invalid. '
              'Please check the name and try again.')


@pytest.mark.parametrize('command', [
    Command('ping example.invalid', ping_error),
    Command('curl http://example.invalid', 'getaddrinfo failed'),
    Command('nslookup example.invalid', '*** server not found')])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    Command('ping example.com', 'Reply from 93.184.216.34: bytes=32 time=8ms'),
    Command('ipconfig /flushdns', 'getaddrinfo failed'),
    Command('ls', '')])
def test_not_match(command):
    assert not match(command)


def test_get_new_command():
    assert get_new_command(Command('ping example.invalid', ping_error)) \
        == 'ipconfig /flushdns && ping example.invalid'
