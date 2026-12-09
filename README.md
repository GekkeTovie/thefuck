# The Fuck — Windows Support Fork

[![Build Status](https://github.com/GekkeTovie/thefuck/actions/workflows/test.yml/badge.svg?branch=windows-support)](https://github.com/GekkeTovie/thefuck/actions/workflows/test.yml)
[![MIT License](https://img.shields.io/badge/license-MIT-007EC7.svg)](LICENSE.md)

**The Fuck** corrects errors in your previous console command.

> This is a fork of [nvbn/thefuck](https://github.com/nvbn/thefuck) with native **Windows support** (PowerShell 5.1, PowerShell 7, and `cmd.exe`), standalone release binaries that require no Python on the target machine, and full compatibility with Linux and macOS shells. Development happens on the [`windows-support`](https://github.com/GekkeTovie/thefuck/tree/windows-support) branch.

---

## Examples

### Windows (PowerShell / `cmd.exe`)

```powershell
PS C:\Projects> git stauts
git: 'stauts' is not a git command. See 'git --help'.

PS C:\Projects> fuck
git status [enter/↑/↓/ctrl+c]
On branch windows-support
nothing to commit, working tree clean
```

```powershell
PS C:\> winget instal git
Unrecognized command: 'instal'

PS C:\> fuck
winget install git [enter/↑/↓/ctrl+c]
```

### Linux / macOS

```bash
➜ apt-get install vim
E: Could not open lock file /var/lib/dpkg/lock - open (13: Permission denied)

➜ fuck
sudo apt-get install vim [enter/↑/↓/ctrl+c]
```

---

## Supported Platforms & Shells

| Platform | Shells | Standalone binary | Instant mode |
| --- | --- | --- | --- |
| **Windows** | PowerShell 5.1, PowerShell 7 (`pwsh`), `cmd.exe` | Yes (`thefuck-windows-x86_64.zip`) | No |
| **Windows (Git Bash)** | `bash` (uses the Windows `thefuck.exe` on `PATH`) | Yes (via Windows zip) | No *(POSIX `pty` required)* |
| **WSL** | `bash`, `zsh`, `fish`, `tcsh` | Yes (`thefuck-linux-x86_64.zip`) | Yes (`bash` / `zsh`, Python 3) |
| **Linux** | `bash`, `zsh`, `fish`, `tcsh` | Yes (`thefuck-linux-x86_64.zip`) | Yes (`bash` / `zsh`, Python 3) |
| **macOS** | `bash`, `zsh`, `fish`, `tcsh` | No (use wheel or checkout) | Yes (`bash` / `zsh`, Python 3) |

---

## Installation

Pre-built releases are published on the [GitHub Releases page](https://github.com/GekkeTovie/thefuck/releases). Each release ships:

| File | Contents |
| --- | --- |
| `thefuck-windows-x86_64.zip` | `thefuck.exe`, `fuck.cmd`, `install.ps1`, `README.txt`, `LICENSE.md` |
| `thefuck-linux-x86_64.zip` | `thefuck`, `install.sh`, `README.txt`, `LICENSE.md` |
| `thefuck-*.whl` | Python wheel package |
| `SHA256SUMS.txt` | SHA-256 checksums for all release files |

For step-by-step instructions, checksum verification, and manual setup options, see [INSTALL.md](INSTALL.md).

> **Note:** `pip install thefuck`, Homebrew, and OS package managers install **upstream** `nvbn/thefuck` without Windows support. Use a release from this repository or install from the `windows-support` branch.

### Windows (PowerShell 5.1, PowerShell 7, and `cmd.exe`)

#### Option A: Standalone release (recommended — no Python required)

1. Download `thefuck-windows-x86_64.zip` from [Releases](https://github.com/GekkeTovie/thefuck/releases) and extract it to a permanent folder (for example `%LOCALAPPDATA%\thefuck`). Keep all files together.
2. Open PowerShell in that folder and run:

   ```powershell
   .\install.ps1
   ```

   If PowerShell blocks local scripts, bypass the policy for this command only:

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\install.ps1
   ```

3. Open a new PowerShell or `cmd.exe` window and type `fuck`.

`install.ps1` adds the folder to your **user `PATH`** (no administrator rights needed) and writes a single marked block (`# >>> thefuck >>>` … `# <<< thefuck <<<`) to `$PROFILE`. Nothing else in your profile is modified, and re-running it safely updates the block. Pass `-WhatIf` to preview changes without writing.

In `cmd.exe`, `fuck.cmd` on your `PATH` *is* the alias (no profile hook needed). It runs the corrected command via `call` in the current console so `cd` and `set` persist.

#### Option B: Install from a checkout (requires Python 3.5+)

```powershell
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python -m pip install --user .
```

Then add the hook to your PowerShell `$PROFILE` (or run it for the current session):

```powershell
Invoke-Expression (thefuck --alias | Out-String)
```

Or run `.\scripts\fuck.ps1` from the checkout to write the `$PROFILE` block and load `fuck` into the current PowerShell session automatically.

> **Important:** Use `Invoke-Expression (thefuck --alias | Out-String)` — **not** `iex "$(thefuck --alias)"`. The Windows PowerShell hook is a multi-line function, and `"$(...)"` collapses lines with spaces instead of newlines.

### Git Bash and WSL

* **Git Bash:** uses the bash adapter once `thefuck.exe` is on your Windows `PATH` (for example after running `install.ps1`). Add to `~/.bashrc`:

  ```bash
  eval "$(thefuck --alias)"
  ```

  Restart Git Bash or run `source ~/.bashrc`. *(Experimental instant mode is not available in Git Bash on Windows because the Windows binary has no POSIX `pty`/`termios`.)*

* **WSL:** runs Linux — follow the Linux instructions below inside your WSL distribution.

### Linux (`bash`, `zsh`, `fish`, `tcsh`)

#### Option A: Standalone release (no Python required)

```bash
unzip thefuck-linux-x86_64.zip
cd thefuck-linux-x86_64
./install.sh
```

`install.sh` installs `thefuck` to `~/.local/bin` (override with `PREFIX=/usr/local ./install.sh`) and adds a marked hook block to any existing `~/.bashrc`, `~/.zshrc`, or `~/.config/fish/config.fish`. Use `./install.sh --no-hook` to manage your shell config manually.

#### Option B: Wheel or checkout (`pip`)

From a downloaded release wheel:

```bash
python3 -m pip install --user ./thefuck-*.whl
```

Or from a checkout:

```bash
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python3 -m pip install --user .
```

Then add the hook to your shell config:

```bash
eval "$(thefuck --alias)"        # ~/.bashrc or ~/.zshrc
```

```fish
thefuck --alias | source         # ~/.config/fish/config.fish
```

### macOS

There is no pre-built macOS binary. Install from a release wheel:

```bash
python3 -m pip install --user ./thefuck-*.whl
```

Or from a checkout:

```bash
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python3 -m pip install --user .
```

Then add `eval "$(thefuck --alias)"` to `~/.zshrc` or `~/.bashrc` (or `thefuck --alias | source` for fish).

---

## Usage

Run a mistyped command, then run `fuck`:

* Press **Enter** to run the suggested fix.
* Press **↑ / ↓** to cycle through alternative suggestions.
* Press **Ctrl+C** to abort.

### CLI Options

| Flag | Effect |
| --- | --- |
| `fuck -y`, `--yes`, `--yeah`, `--hard` | Run the first fix immediately without confirmation |
| `fuck -r`, `--repeat` | Repeat fixing until the command succeeds |
| `fuck -d`, `--debug` | Print debug output showing matched rules and timing |
| `thefuck --version` | Show version, Python version, and detected shell |

### Custom Alias Name

Pass any name to `--alias`:

```powershell
# PowerShell
Invoke-Expression (thefuck --alias oops | Out-String)
```

```bash
# bash / zsh / Git Bash
eval "$(thefuck --alias oops)"
```

```bat
:: cmd.exe (or rename fuck.cmd)
doskey oops=fuck.cmd $*
```

---

## Updating & Uninstalling

### Updating

* **Windows (release):** Extract the new `thefuck-windows-x86_64.zip` over your install folder (or into a new folder) and run `.\install.ps1` again. It updates the marked `# >>> thefuck >>>` block in `$PROFILE` in place.
* **Linux (release):** Extract the new `thefuck-linux-x86_64.zip` and run `./install.sh` again to overwrite the binary in `~/.local/bin`.
* **Checkout:**

  ```bash
  git pull
  python -m pip install --user --upgrade .
  ```

### Uninstalling

* **Windows (release):** Run `.\install.ps1 -Uninstall` to remove the `$PROFILE` block and user `PATH` entry, then delete the extracted folder.
* **Linux (release):** Run `./install.sh --uninstall` to remove the shell hook blocks, then delete `~/.local/bin/thefuck`.
* **pip:** Remove the hook line from your shell config and run `python -m pip uninstall thefuck`.

Your settings folder (`%APPDATA%\thefuck` on Windows, `~/.config/thefuck` on Linux/macOS) is left untouched; remove it manually if you want a clean slate.

---

## What's Different from Upstream

* **PowerShell 5.1 & PowerShell 7 (`pwsh`):** Defines a real `fuck` function that skips its own alias entries in history (so consecutive `fuck` calls work), forwards flags (`-y`, `-r`, `-d`) cleanly via `THEFUCK_ARGUMENT_PLACEHOLDER`, and executes fixes with `Invoke-Expression` so `cd` and `$env:` changes persist.
* **`cmd.exe`:** Ships `fuck.cmd` reading `doskey /history` and executing fixes with `call` inside the same console so `cd` and `set` persist.
* **Windows-aware command handling:** Non-POSIX `shlex` splitting preserves Windows paths like `C:\Program Files`, and previous commands are re-run via the matching shell interpreter (`powershell.exe`, `pwsh`, or `cmd /c`).
* **Native Windows config path:** Stores settings and custom rules in `%APPDATA%\thefuck` instead of `~/.config/thefuck`.
* **Standalone builds:** PyInstaller spec (`packaging/thefuck.spec`) bundles rules and hidden imports into self-contained Windows and Linux release archives.
* **8 Windows-specific rules:**

| Rule | What it fixes |
| --- | --- |
| `cd_drive` | Adds `/d` when `cd` targets another drive letter |
| `choco_unknown_command` | Corrects mistyped Chocolatey subcommands (e.g. `choco instal`) |
| `del_directory` | Switches `del` to `rmdir /s /q` when targeting a directory |
| `ipconfig_flush_dns` | Flushes DNS cache before retrying an unresolved host |
| `pip_on_windows` | Replaces `pip` with `py -m pip` when `pip` is not on `PATH` |
| `python_on_windows` | Replaces `python` with the Windows `py` launcher |
| `windows_unix_command` | Maps common Unix commands (e.g. `ls`) to `cmd.exe` equivalents (`dir`) |
| `winget_unknown_command` | Corrects mistyped `winget` subcommands (e.g. `winget instal`) |

---

## Configuration & Custom Rules

Settings are created automatically on first run:

| Platform | Settings file | Custom rules directory |
| --- | --- | --- |
| **Windows** | `%APPDATA%\thefuck\settings.py` | `%APPDATA%\thefuck\rules\` |
| **Linux / macOS** | `$XDG_CONFIG_HOME/thefuck/settings.py` *(default `~/.config/thefuck/settings.py`)* | `$XDG_CONFIG_HOME/thefuck/rules/` |

### Common Settings

| Option (`settings.py`) | Environment variable | Default | Description |
| --- | --- | --- | --- |
| `rules` | `THEFUCK_RULES` | `DEFAULT_RULES` | Enabled rules (`:`-separated in env) |
| `exclude_rules` | `THEFUCK_EXCLUDE_RULES` | `[]` | Disabled rules (`:`-separated in env) |
| `require_confirmation` | `THEFUCK_REQUIRE_CONFIRMATION` | `True` | Prompt before executing fixed command |
| `wait_command` | `THEFUCK_WAIT_COMMAND` | `3` | Timeout (seconds) when re-running previous command |
| `wait_slow_command` | `THEFUCK_WAIT_SLOW_COMMAND` | `15` | Timeout (seconds) for commands in `slow_commands` |
| `slow_commands` | `THEFUCK_SLOW_COMMANDS` | `['lein', 'react-native', 'gradle', './gradlew', 'vagrant']` | Commands given extra timeout |
| `no_colors` | `THEFUCK_NO_COLORS` | `False` | Disable colored output |
| `priority` | `THEFUCK_PRIORITY` | `{}` | Rule ordering (`rule=priority` in env; lower runs first) |
| `debug` | `THEFUCK_DEBUG` | `False` | Enable debug output |
| `history_limit` | `THEFUCK_HISTORY_LIMIT` | `None` | Maximum history entries to scan |
| `alter_history` | `THEFUCK_ALTER_HISTORY` | `True` | Push the fixed command to shell history |
| `num_close_matches` | `THEFUCK_NUM_CLOSE_MATCHES` | `3` | Maximum fuzzy matches to suggest |
| `excluded_search_path_prefixes` | `THEFUCK_EXCLUDED_SEARCH_PATH_PREFIXES` | `[]` | Path prefixes skipped when scanning executables |

### Writing a Custom Rule

Drop a `.py` file into your custom rules directory implementing `match(command)` and `get_new_command(command)`:

```python
def match(command):
    return 'permission denied' in command.output.lower()


def get_new_command(command):
    return 'sudo {}'.format(command.script)


# Optional:
enabled_by_default = True
priority = 1000       # lower runs first
requires_output = True
```

You can also distribute third-party rules as a Python package named `thefuck_contrib_<name>` containing a `rules/` subpackage.

---

## Experimental Instant Mode

On **Linux, macOS, and WSL** with **Python 3** and **`bash` or `zsh`**, instant mode logs terminal output via a PTY instead of re-running the failed command:

```bash
eval "$(thefuck --alias --enable-experimental-instant-mode)"
```

Instant mode is not supported on native Windows shells (PowerShell, `cmd.exe`, or Git Bash) because it relies on POSIX `pty`/`termios`.

---

## Development & Releases

### Local Test Setup (Windows)

```powershell
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
```

Run unit tests for shells and rules:

```powershell
python -m pytest -q --capture=sys tests/shells tests/rules
```

Run end-to-end Windows hook tests (starts isolated child PowerShell 5.1, PowerShell 7, and `cmd.exe` sessions using temporary `APPDATA`/`USERPROFILE`/`TEMP` — your own profile is never touched):

```powershell
python -m pytest -q --capture=sys tests/functional/test_windows_shells.py --enable-functional
```

Linting uses `flake8` (configured in `tox.ini`).

### Release Workflow

Pushing a `v*` tag (for example `v3.32.1`) triggers [`.github/workflows/release.yml`](.github/workflows/release.yml), which:

1. Freezes standalone Windows and Linux binaries with PyInstaller (`packaging/thefuck.spec`).
2. Smoke-tests both binaries (including running `thefuck.exe` on Windows with Python stripped from `PATH`).
3. Builds `thefuck-windows-x86_64.zip`, `thefuck-linux-x86_64.zip`, the Python wheel, and `SHA256SUMS.txt`.
4. Publishes the GitHub Release using [`RELEASE_NOTES.md`](RELEASE_NOTES.md) plus auto-generated notes.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

---

## License

MIT — see [LICENSE.md](LICENSE.md).
