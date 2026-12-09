# -*- coding: utf-8 -*-

import pytest
from thefuck.shells import Powershell


@pytest.mark.usefixtures('isfile', 'no_memoize', 'no_cache')
class TestPowershell(object):
    @pytest.fixture
    def shell(self):
        return Powershell()

    def test_and_(self, shell):
        assert shell.and_('ls', 'cd') == '(ls) -and (cd)'

    def test_or_(self, shell):
        assert shell.or_('ls', 'cd') == '(ls) -or (cd)'

    def test_app_alias(self, shell):
        alias = shell.app_alias('fuck')
        assert 'function fuck' in alias
        assert 'function FUCK' in shell.app_alias('FUCK')
        assert "'thefuck'" in alias
        assert 'Invoke-Expression' in alias
        assert '$tfPrevious THEFUCK_ARGUMENT_PLACEHOLDER @args' in alias

    def test_app_alias_reads_a_real_previous_command(self, shell):
        alias = shell.app_alias('fuck')
        # `(Get-History -Count 1)` returns the `fuck` line itself, because
        # PSReadLine adds it when the line is accepted.
        assert 'Get-History -Count 1)' not in alias
        assert '-Count 32' in alias
        # Own history entries have to be skipped, so `fuck` twice works:
        assert 'StartsWith($tfAlias)' in alias
        # And an explicit previous command wins, which the tests rely on:
        assert 'TF_PREV_COMMAND' in alias

    def test_how_to_configure(self, shell):
        config = shell.how_to_configure()
        assert not config.can_configure_automatically
        assert 'Out-String' in config.content
        assert '"$(' not in config.content

    def test_uses_non_posix_shlex(self, shell):
        assert shell.uses_posix_shlex is False

    def test_split_command_keeps_windows_paths(self, shell):
        assert shell.split_command(r'cd "C:\Program Files"') == \
            ['cd', r'C:\Program Files']

    def test_info_from_alias_env(self, shell, os_environ):
        os_environ['TF_PS_VERSION'] = '7.4.1'
        assert shell.info() == 'PowerShell 7.4.1'

    def test_get_version_prefers_pwsh(self, shell, mocker):
        proc = mocker.Mock()
        proc.stdout.read.return_value = b'7.4.1\r\n'
        popen = mocker.patch('thefuck.shells.powershell.Popen',
                             return_value=proc)
        assert shell._get_version() == '7.4.1'
        assert popen.call_args_list[0][0][0][0] == 'pwsh'

    def test_get_version_falls_back_to_windows_powershell(self, shell, mocker):
        proc = mocker.Mock()
        proc.stdout.read.return_value = b'5.1.17763.316\r\n'
        popen = mocker.patch('thefuck.shells.powershell.Popen',
                             side_effect=[OSError, proc])
        assert shell._get_version() == '5.1.17763.316'
        assert popen.call_args_list[0][0][0][0] == 'pwsh'
        assert popen.call_args_list[1][0][0][0] == 'powershell.exe'

    def test_get_version_error(self, shell, mocker):
        mocker.patch('thefuck.shells.powershell.Popen', side_effect=OSError)
        with pytest.raises(OSError):
            shell._get_version()

    def test_get_interpreter(self, shell, os_environ):
        assert shell.get_interpreter() == 'powershell.exe'
        os_environ['TF_PS_VERSION'] = '7.4.1'
        assert shell.get_interpreter() == 'pwsh'

    def test_get_command_runner(self, shell):
        args, use_shell = shell.get_command_runner('dir')
        assert args[0] == 'powershell.exe'
        assert '-NoProfile' in args
        assert '-NonInteractive' in args
        assert args[-1] == 'dir'
        assert use_shell is False

    def test_history_file_is_psreadline(self, shell, os_environ):
        os_environ['APPDATA'] = r'C:\Users\merlijn\AppData\Roaming'
        name = shell._get_history_file_name()
        assert 'PSReadLine' in name
        assert name.endswith('ConsoleHost_history.txt')

    def test_without_appdata_there_is_no_history_file(self, shell):
        assert shell._get_history_file_name() == ''
