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


@pytest.fixture
def sandbox(tmp_path, monkeypatch, source_root):
    """A throwaway home plus a `thefuck.cmd` shim that runs this checkout."""
    home = tmp_path / 'home'
    home.mkdir()

    for name in ('APPDATA', 'LOCALAPPDATA', 'USERPROFILE', 'HOME',
                 'TEMP', 'TMP'):
        monkeypatch.setenv(name, str(home))

    work = tmp_path / 'work'
    work.mkdir()
    subprocess.check_call(['git', 'init', '--quiet', str(work)])

    shim_dir = tmp_path / 'bin'
    shim_dir.mkdir()
    (shim_dir / 'thefuck.cmd').write_text(
        '@echo off\r\n"{0}" -m thefuck %*\r\n'.format(sys.executable))

    scripts = source_root / 'scripts'
    monkeypatch.setenv('PATH', os.pathsep.join(
        [str(shim_dir), str(scripts), os.environ['PATH']]))
    monkeypatch.setenv('PYTHONPATH', str(source_root))

    # No interactive confirmation: there is no console to press Enter on.
    monkeypatch.setenv('THEFUCK_REQUIRE_CONFIRMATION', 'false')
    monkeypatch.delenv('TF_SHELL', raising=False)

    return {'home': home, 'work': work, 'tmp': tmp_path}


def _run(args, cwd, env=None):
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
                  cwd=sandbox['tmp'])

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
         cwd=sandbox['tmp'])

    assert (sandbox['home'] / 'thefuck' / 'settings.py').is_file()


def test_cmd_hook_runs_the_fix(sandbox):
    env = dict(os.environ)
    env['TF_PREV_COMMAND'] = FAILING_COMMAND

    result = _run(['cmd.exe', '/c', 'fuck'], cwd=sandbox['work'], env=env)

    assert result.returncode == 0, result.stdout
    assert EXPECTED_MARKER in result.stdout
    # cmd has no functions, so the alias is the batch file itself:
    assert 'fuck.cmd' in Cmd().app_alias('fuck')
