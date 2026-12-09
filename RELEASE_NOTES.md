This fork adds working Windows support to The Fuck. The source is
[GekkeTovie/thefuck](https://github.com/GekkeTovie/thefuck), a fork of
[nvbn/thefuck](https://github.com/nvbn/thefuck).

## What is new in 3.32.1

- **PowerShell 5.1 and 7**: a real `fuck` function. It reads the newest history
  entry that is not the alias, so two `fuck` calls in a row both work. It runs
  the fix with `Invoke-Expression`, so `cd` and `$env:` changes stay.
- **cmd.exe**: `fuck.cmd` reads `doskey /history` and runs the fix with `call` in
  the same console, so `cd` and `set` keep their effect.
- **Git Bash**: uses the bash hook, as before.
- **New Windows rules**: `cd_drive`, `choco_unknown_command`, `del_directory`,
  `ipconfig_flush_dns`, `pip_on_windows`, `python_on_windows`,
  `windows_unix_command` and `winget_unknown_command`.
- **Standalone builds**: the Windows and Linux archives need no Python.
- **Docs**: per-platform install steps in the README and in `INSTALL.md`.

## Install on Windows

1. Download `thefuck-windows-x86_64.zip` and unpack it, for example to
   `%LOCALAPPDATA%\thefuck`.
2. In PowerShell, in that folder, run `.\install.ps1`.
3. Open a new PowerShell or cmd.exe window and type `fuck`.

The installer adds the folder to your user `PATH` and puts one marked block in
your PowerShell profile. No administrator rights are needed. Undo it with
`.\install.ps1 -Uninstall`.

## Install on Linux

1. Download `thefuck-linux-x86_64.zip` and unpack it.
2. Run `./install.sh`. It copies the binary to `~/.local/bin` and adds the shell
   hook to `~/.bashrc`, `~/.zshrc` or the fish config.
3. Open a new shell and type `fuck`.

A wheel is in the same release if you prefer `pip install --user`.
`SHA256SUMS.txt` holds the checksum of each file.

## Tests

`pytest tests/shells tests/rules` and `pytest tests/functional/test_windows_shells.py --enable-functional` (PowerShell 5.1, PowerShell 7, and `cmd.exe`) pass on Windows.
