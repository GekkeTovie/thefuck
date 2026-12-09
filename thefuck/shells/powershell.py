# -*- encoding: utf-8 -*-
"""PowerShell 5.1 and 7 (``pwsh``) support.

The previous command is *not* ``(Get-History -Count 1)``: PSReadLine adds the
line to the history as soon as it is accepted, so inside the function that would
return the ``fuck`` call itself. Instead we take the newest history entry that
isn't the alias, which also makes repeated ``fuck`` calls work.

The fix is applied with ``Invoke-Expression`` in the current session, so ``cd``
and ``$env:`` changes survive. That is the PowerShell equivalent of bash's
``eval`` and requires the same trust in the rules that upstream already assumes.
"""
import os
from subprocess import Popen, PIPE

from ..const import ARGUMENT_PLACEHOLDER
from ..utils import DEVNULL
from .generic import Generic, ShellConfiguration


ALIAS_TEMPLATE = u'''function {alias} {{
    $tfPrevious = $env:TF_PREV_COMMAND
    if ([string]::IsNullOrWhiteSpace($tfPrevious)) {{
        $tfAlias = '{alias}'
        $tfPrevious = Get-History -Count 32 -ErrorAction SilentlyContinue |
            Where-Object {{ $_.CommandLine -and -not $_.CommandLine.Trim().StartsWith($tfAlias) }} |
            Select-Object -Last 1 -ExpandProperty CommandLine
    }}
    if ([string]::IsNullOrWhiteSpace($tfPrevious)) {{
        Write-Host 'The Fuck: no previous command found'
        return
    }}
    $tfExe = $env:THEFUCK_COMMAND
    if ([string]::IsNullOrWhiteSpace($tfExe)) {{ $tfExe = 'thefuck' }}
    $tfOldEncoding = $env:PYTHONIOENCODING
    $env:TF_SHELL = 'powershell'
    $env:TF_ALIAS = '{alias}'
    $env:TF_PS_VERSION = $PSVersionTable.PSVersion.ToString()
    $env:PYTHONIOENCODING = 'utf-8'
    $tfCommand = (& $tfExe $tfPrevious {placeholder} @args | Out-String).Trim()
    $env:PYTHONIOENCODING = $tfOldEncoding
    if (-not [string]::IsNullOrWhiteSpace($tfCommand)) {{
        if (Get-Command Clear-History -ErrorAction SilentlyContinue) {{
            try {{ Clear-History -Count 1 -ErrorAction SilentlyContinue }} catch {{ }}
        }}
        Invoke-Expression $tfCommand
    }}
    [Console]::ResetColor()
}}
'''


class Powershell(Generic):
    friendly_name = 'PowerShell'
    uses_posix_shlex = False

    def app_alias(self, alias_name):
        return ALIAS_TEMPLATE.format(alias=alias_name,
                                     placeholder=ARGUMENT_PLACEHOLDER)

    def and_(self, *commands):
        return u' -and '.join('({0})'.format(c) for c in commands)

    def or_(self, *commands):
        return u' -or '.join('({0})'.format(c) for c in commands)

    def how_to_configure(self):
        return ShellConfiguration(
            content=u'Invoke-Expression (thefuck --alias | Out-String)',
            path='$profile',
            reload='. $profile',
            can_configure_automatically=False)

    def get_command_runner(self, command):
        return [self.get_interpreter(), '-NoProfile', '-NonInteractive',
                '-Command', command], False

    def get_interpreter(self):
        """Returns the PowerShell executable that matches this session."""
        version = os.environ.get('TF_PS_VERSION', '')
        major = version.split('.')[0]
        if major.isdigit() and int(major) >= 6:
            return 'pwsh'
        return 'powershell.exe'

    def _get_history_file_name(self):
        """PSReadLine keeps a plain text history file per user."""
        appdata = os.environ.get('APPDATA')
        if not appdata:
            return ''
        return os.path.join(appdata, 'Microsoft', 'Windows', 'PowerShell',
                            'PSReadLine', 'ConsoleHost_history.txt')

    def _get_version(self):
        """Returns the version of the current shell."""
        from_alias = os.environ.get('TF_PS_VERSION')
        if from_alias:
            return from_alias

        last_error = None
        for executable in ('pwsh', 'powershell.exe'):
            try:
                proc = Popen(
                    [executable, '-NoProfile', '-Command',
                     '$PSVersionTable.PSVersion.ToString()'],
                    stdout=PIPE,
                    stderr=DEVNULL)
            except OSError as e:
                last_error = e
                continue
            lines = proc.stdout.read().decode('utf-8').strip().splitlines()
            if lines:
                return lines[-1].strip()

        raise last_error or OSError('PowerShell executable not found')
