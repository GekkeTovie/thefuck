# -*- coding: utf-8 -*-
"""End-to-end checks of the Windows hooks.

Everything runs in a *child* shell that is started with `-NoProfile` and a
temporary `APPDATA`/`USERPROFILE`/`TEMP`, so the machine running the tests
keeps its real profile, settings and history.

The previous command is passed through `TF_PREV_COMMAND`. A non-interactive
`cmd` has no `doskey` history at all, and whether a `-NoProfile` PowerShell
records `Get-History` entries depends on the host, so the hook's history lookup
is covered by the unit tests and this covers the rest of the chain: reading the
previous command, calling the rules, and running the corrected command in the
current session.
"""
import os
import shutil
import subprocess
import sys

import pytest

from thefuck.shells import Cmd, Powershell

pytestmark = [pytest.mark.functional,
              pytest.mark.skipif(sys.platform != 'win32',
                                 reason='Windows only')]

FAILING_COMMAND = 'git stauts'
EXPECTED_MARKER = 'On branch'
_BASE_ENV = dict(os.environ)


@pytest.fixture(autouse=True)
def os_environ():
    """Keep the real Windows environment available for child shells and tmp_path."""
    return _BASE_ENV


@pytest.fixture
def sandbox(tmp_path, source_root):
    """A throwaway home plus a `thefuck.cmd` shim that runs this checkout."""
    home = tmp_path / 'home'
    home.mkdir()

    work = tmp_path / 'work'
    work.mkdir()
    subprocess.check_call(['git', 'init', '--quiet', str(work)])

    shim_dir = tmp_path / 'bin'
    shim_dir.mkdir()
    (shim_dir / 'thefuck.cmd').write_text(
        '@echo off\r\n"{0}" -m thefuck %*\r\n'.format(sys.executable))

    scripts = source_root / 'scripts'
    env = dict(_BASE_ENV)
    for name in ('APPDATA', 'LOCALAPPDATA', 'USERPROFILE', 'HOME',
                 'TEMP', 'TMP'):
        env[name] = str(home)
    env['PATH'] = os.pathsep.join(
        [str(shim_dir), str(scripts), _BASE_ENV.get('PATH', '')])
    env['PYTHONPATH'] = str(source_root)
    # No interactive confirmation: there is no console to press Enter on.
    env['THEFUCK_REQUIRE_CONFIRMATION'] = 'false'
    env.pop('TF_SHELL', None)
    env.pop('THEFUCK_COMMAND', None)

    return {'home': home, 'work': work, 'tmp': tmp_path, 'env': env}


def _run(args, cwd, env):
    return subprocess.run(args, cwd=str(cwd), env=env,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          universal_newlines=True, timeout=180)


@pytest.fixture(params=['powershell.exe', 'pwsh'])
def powershell(request):
    if shutil.which(request.param) is None:
        pytest.skip('{} is not installed'.format(request.param))
    return request.param


def test_powershell_hook_runs_the_fix(sandbox, powershell):
    hook = sandbox['tmp'] / 'hook.ps1'
    hook.write_text(Powershell().app_alias('fuck'), encoding='utf-8')

    script = (
        ". '{hook}'\n"
        "Set-Location '{work}'\n"
        "$env:TF_PREV_COMMAND = '{failed}'\n"
        "fuck\n"
        "exit $LASTEXITCODE\n"
    ).format(hook=hook.as_posix(), work=sandbox['work'].as_posix(),
             failed=FAILING_COMMAND)

    result = _run([powershell, '-NoProfile', '-NonInteractive',
                   '-ExecutionPolicy', 'Bypass', '-Command', script],
                  cwd=sandbox['tmp'], env=sandbox['env'])

    assert result.returncode == 0, result.stdout
    assert EXPECTED_MARKER in result.stdout
    # The hook defines a real function and doesn't fall back to a bash alias:
    assert 'alias' not in Powershell().app_alias('fuck').split('\n')[0]


def test_powershell_writes_settings_to_appdata(sandbox, powershell):
    hook = sandbox['tmp'] / 'hook.ps1'
    hook.write_text(Powershell().app_alias('fuck'), encoding='utf-8')

    script = (
        ". '{hook}'\n"
        "Set-Location '{work}'\n"
        "$env:TF_PREV_COMMAND = 'git stauts'\n"
        "fuck > $null\n"
        "exit 0\n"
    ).format(hook=hook.as_posix(), work=sandbox['work'].as_posix())

    _run([powershell, '-NoProfile', '-NonInteractive',
          '-ExecutionPolicy', 'Bypass', '-Command', script],
         cwd=sandbox['tmp'], env=sandbox['env'])

    assert (sandbox['home'] / 'thefuck' / 'settings.py').is_file()


def test_powershell_profile_line_and_flags(sandbox, powershell):
    script = (
        "Set-Location '{work}'\n"
        "$env:THEFUCK_REQUIRE_CONFIRMATION = 'true'\n"
        "$env:TF_SHELL = 'powershell'\n"
        "Invoke-Expression (thefuck --alias | Out-String)\n"
        "$env:TF_PREV_COMMAND = '{failed}'\n"
        "fuck -y\n"
        "exit $LASTEXITCODE\n"
    ).format(work=sandbox['work'].as_posix(), failed=FAILING_COMMAND)

    result = _run([powershell, '-NoProfile', '-NonInteractive',
                   '-ExecutionPolicy', 'Bypass', '-Command', script],
                  cwd=sandbox['tmp'], env=sandbox['env'])

    assert result.returncode == 0, result.stdout
    assert EXPECTED_MARKER in result.stdout


def test_cmd_hook_runs_the_fix(sandbox):
    env = dict(sandbox['env'])
    env['TF_PREV_COMMAND'] = FAILING_COMMAND
    env['THEFUCK_REQUIRE_CONFIRMATION'] = 'true'

    result = _run(['cmd.exe', '/c', 'fuck', '-y'],
                  cwd=sandbox['work'], env=env)

    assert result.returncode == 0, result.stdout
    assert EXPECTED_MARKER in result.stdout
    # cmd has no functions, so the alias is the batch file itself:
    assert 'fuck.cmd' in Cmd().app_alias('fuck')
