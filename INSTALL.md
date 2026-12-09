# Installing The Fuck (Windows support fork)

This is the long version of the install. [README.md](README.md) has the short
version.

Source: <https://github.com/GekkeTovie/thefuck>, branch `windows-support`.
It is a fork of [nvbn/thefuck](https://github.com/nvbn/thefuck).

## What is in a release

The `Release` workflow builds these files on a `v*` tag push, and a manual run
keeps them as workflow artifacts:

| File | Content |
| --- | --- |
| `thefuck-windows-x86_64.zip` | `thefuck.exe`, `fuck.cmd`, `install.ps1`, `README.txt`, `LICENSE.md` |
| `thefuck-linux-x86_64.zip` | `thefuck`, `install.sh`, `README.txt`, `LICENSE.md` |
| `thefuck-*.whl` | the Python package |
| `SHA256SUMS.txt` | the checksum of each file above |

The binary is frozen with PyInstaller, so the target machine needs no Python.

Download releases from the
[releases page](https://github.com/GekkeTovie/thefuck/releases), or install
from a checkout as described below.

## Windows

Works in Windows PowerShell 5.1, PowerShell 7 (`pwsh`) and `cmd.exe`.

### From the archive

1. Unpack `thefuck-windows-x86_64.zip` where you want to keep it, for example
   `%LOCALAPPDATA%\thefuck`. Keep the files together: `install.ps1` looks for
   `thefuck.exe` next to itself.
2. In PowerShell, in that folder:

   ```powershell
   .\install.ps1
   ```

   Does PowerShell refuse to run the script? Then run it for this session only:

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\install.ps1
   ```

3. Open a new PowerShell or `cmd.exe` window and type `fuck`.

`install.ps1` does two things:

* it adds the folder to your *user* `PATH`, so no administrator rights are
  needed;
* it writes one marked block (`# >>> thefuck >>>` up to `# <<< thefuck <<<`) to
  your `$PROFILE` that loads the `fuck` function.

Nothing else in the profile is touched, and re-running it safely updates the
block in place. Add `-WhatIf` to see what the script would change.

### From a checkout

Needs Python 3.5 or newer:

```powershell
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python -m pip install --user .
Invoke-Expression (thefuck --alias | Out-String)   # or add this line to $PROFILE yourself
```

> **Note:** Use `Invoke-Expression (thefuck --alias | Out-String)`, not
> `iex "$(thefuck --alias)"`. The PowerShell hook is a multi-line function, and
> `"$(...)"` joins output lines with spaces instead of newlines.

`pip` puts `thefuck.exe`, `thefuck_firstuse.exe`, `fuck.cmd`, `fuck.bat` and
`fuck.ps1` in your per-user `Scripts` folder. It prints a warning when that
folder is not on `PATH`; add it when you see that warning.

From a checkout you can also run `.\scripts\fuck.ps1`. That script finds
`thefuck` on `PATH`, writes (or updates) the same `$PROFILE` block, and loads
the `fuck` function into the current PowerShell session.

### cmd.exe

`cmd.exe` has no functions, so the alias is `fuck.cmd` on your `PATH`. Type
`fuck` and the batch file:

1. takes the previous command from `doskey /history`;
2. asks `thefuck` for the fix;
3. writes the fix to a temporary `.cmd` file and runs it with `call`.

`call` matters: the fix runs in the same console, so `cd` and `set` keep their
effect. A doskey macro does the same job if you prefer it:

```bat
doskey fuck=fuck.cmd $*
```

### Uninstall

```powershell
.\install.ps1 -Uninstall
```

That removes the profile block and the `PATH` entry. Your settings in
`%APPDATA%\thefuck` stay where they are; delete that folder yourself if you want
them gone.

## Git Bash and WSL

Git Bash is bash, so it uses the bash adapter. Add one line to `~/.bashrc`:

```bash
eval "$(thefuck --alias)"
```

Then open a new shell, or run `source ~/.bashrc`. A different name works too:

```bash
eval "$(thefuck --alias FUCK)"
```

`thefuck` must be on `PATH`. The Windows install above puts it there.
Experimental instant mode (`--enable-experimental-instant-mode`) is not
available in Git Bash on Windows because the Windows binary has no POSIX
`pty`/`termios` support.

WSL is Linux. Use the Linux steps inside the distribution (where instant mode
does work with Python 3 on bash/zsh); the Windows binary is not used there.

## Linux

### From the archive

```bash
unzip thefuck-linux-x86_64.zip
cd thefuck-linux-x86_64
./install.sh
```

`install.sh` copies the binary to `~/.local/bin` and adds one marked block to
`~/.bashrc`, `~/.zshrc` and the fish config, for the files that exist. Set
`PREFIX` to install somewhere else:

```bash
PREFIX=/usr/local ./install.sh
```

Skip the shell hook and add it yourself:

```bash
./install.sh --no-hook
eval "$(thefuck --alias)"
```

### From a checkout

```bash
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python3 -m pip install --user .
eval "$(thefuck --alias)"     # in fish: thefuck --alias | source
```

### Uninstall

```bash
./install.sh --uninstall
```

That removes the shell blocks. The binary in `~/.local/bin` and the settings in
`~/.config/thefuck` stay; delete them by hand.

## macOS

There is no macOS binary. Install from a release wheel:

```bash
python3 -m pip install --user ./thefuck-*.whl
eval "$(thefuck --alias)"     # add this to ~/.zshrc or ~/.bashrc
```

Or from a checkout:

```bash
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python3 -m pip install --user .
eval "$(thefuck --alias)"     # in fish: thefuck --alias | source
```

## Checksums

`SHA256SUMS.txt` ships with the release. Check a download before you run it:

```bash
sha256sum -c SHA256SUMS.txt
```

```powershell
Get-FileHash .\thefuck-windows-x86_64.zip -Algorithm SHA256
```

## Where the settings live

| Platform | File |
| --- | --- |
| Windows | `%APPDATA%\thefuck\settings.py` |
| Linux, macOS | `$XDG_CONFIG_HOME/thefuck/settings.py`, usually `~/.config/thefuck/settings.py` |

The file is created on the first run. See the [Settings](README.md#settings)
section of the README for the options.
