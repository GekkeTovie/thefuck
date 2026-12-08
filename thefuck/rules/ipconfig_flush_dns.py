# -*- encoding: utf-8 -*-
"""Flush the Windows DNS cache when a host can't be resolved."""
from thefuck.shells import shell

DNS_ERRORS = ['could not find host',
              'no such host is known',
              'getaddrinfo failed',
              'server not found']


def match(command):
    output = command.output.lower()
    return (any(error in output for error in DNS_ERRORS)
            and 'ipconfig' not in command.script)


def get_new_command(command):
    return shell.and_('ipconfig /flushdns', command.script)
