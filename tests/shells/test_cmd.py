# -*- coding: utf-8 -*-

import pytest
from thefuck.shells import Cmd


@pytest.mark.usefixtures('no_memoize', 'no_cache')
class TestCmd(object):
    @pytest.fixture
    def shell(self):
        return Cmd()

    def test_friendly_name(self, shell):
        assert shell.friendly_name == 'Cmd'

    def test_uses_non_posix_shlex(self, shell):
        assert shell.uses_posix_shlex is False

    def test_app_alias(self, shell):
        alias = shell.app_alias('fuck')
        assert 'doskey' in alias
        assert 'fuck.cmd' in alias
        assert 'doskey FUCK=fuck.cmd $*' in shell.app_alias('FUCK')

    def test_split_command_keeps_windows_paths(self, shell):
        command = r'copy "C:\Program Files\app.txt" "D:\backup\app.txt"'
        assert shell.split_command(command) == [
            'copy', r'C:\Program Files\app.txt', r'D:\backup\app.txt']

    def test_split_command_with_single_quotes(self, shell):
        assert shell.split_command("dir 'C:\\logs'") == ['dir', r'C:\logs']

    def test_quote(self, shell):
        assert shell.quote(r'C:\Program Files') == r'"C:\Program Files"'

    def test_get_command_runner(self, shell):
        args, use_shell = shell.get_command_runner('dir')
        assert args == ['cmd.exe', '/c', 'dir']
        assert use_shell is False

    def test_get_command_runner_uses_comspec(self, shell, os_environ):
        os_environ['COMSPEC'] = r'C:\Windows\System32\cmd.exe'
        args, _ = shell.get_command_runner('dir')
        assert args[0] == r'C:\Windows\System32\cmd.exe'

    def test_builtin_commands(self, shell):
        builtins = shell.get_builtin_commands()
        assert 'dir' in builtins
        assert 'copy' in builtins
        assert 'del' in builtins
        # Not a cmd builtin, so it must not be hidden from the PATH search:
        assert 'sudo' not in builtins

    def test_get_history_from_env(self, shell, os_environ):
        os_environ['TF_PREV_COMMAND'] = 'git stauts'
        assert shell.get_history() == ['git stauts']

    def test_get_history_from_doskey(self, shell, mocker):
        proc = mocker.Mock()
        proc.stdout.read.return_value = b'git stauts\r\nfuck\r\n'
        mocker.patch('thefuck.shells.cmd.Popen', return_value=proc)
        assert shell.get_history() == ['git stauts']

    def test_get_history_without_doskey(self, shell, mocker):
        mocker.patch('thefuck.shells.cmd.Popen', side_effect=OSError)
        assert shell.get_history() == []
