# -*- coding: utf-8 -*-
"""Shell detection on Windows: `cmd.exe` and `pwsh.exe` have to be recognised,
otherwise The Fuck falls back to a bash alias that cmd can't even parse."""
import pytest
from thefuck.shells import (Cmd, Generic, Powershell, _get_shell_from_env,
                            _get_shell_from_proc)


@pytest.mark.parametrize('name, expected', [
    ('cmd', Cmd),
    ('powershell', Powershell),
    ('pwsh', Powershell)])
def test_from_env(os_environ, name, expected):
    os_environ['TF_SHELL'] = name
    assert isinstance(_get_shell_from_env(), expected)


def test_from_env_unknown_shell(os_environ):
    os_environ['TF_SHELL'] = 'nonsense'
    assert _get_shell_from_env() is None


@pytest.mark.parametrize('exe_name, expected', [
    ('cmd.exe', Cmd),
    ('pwsh.exe', Powershell),
    ('powershell.exe', Powershell),
    ('/usr/bin/zsh', None)])
def test_from_proc(mocker, exe_name, expected):
    proc = mocker.Mock(pid=42)
    proc.name.return_value = exe_name
    proc.parent.return_value = None
    mocker.patch('thefuck.shells.Process', return_value=proc)

    found = _get_shell_from_proc()
    if expected is None:
        assert isinstance(found, Generic)
    else:
        assert isinstance(found, expected)
