The Fuck for Windows
====================

This folder contains everything you need. There is no Python and no compiler
required.

1. Unpack this zip somewhere you want to keep it, for example
   %LOCALAPPDATA%\thefuck.

2. Open PowerShell in that folder and run:

       .\install.ps1

   If PowerShell refuses to run the script, run it for this session only:

       powershell -ExecutionPolicy Bypass -File .\install.ps1

3. Open a new PowerShell window (or a new cmd.exe window) and type:

       fuck

   The hook looks at your previous command, asks the rules for a better one and
   runs it after you press Enter. Arrow keys cycle through alternatives,
   Ctrl+C aborts.

What install.ps1 does
---------------------

* adds this folder to your *user* PATH (no administrator needed), so both
  PowerShell and cmd.exe can find `thefuck.exe` and `fuck.cmd`;
* adds one marked block (`# >>> thefuck >>>`) to your PowerShell profile that
  loads the `fuck` function. Nothing else in the profile is touched, and
  running the script twice is safe.

Uninstall
---------

    .\install.ps1 -Uninstall

That removes the profile block and the PATH entry again.

cmd.exe
-------

cmd.exe has no functions, so there is nothing to hook: `fuck.cmd` on your PATH
*is* the alias. After `install.ps1` (or after adding this folder to PATH
yourself) `fuck` works in cmd.

Notes
-----

* Instant mode is bash/zsh only and is not available here.
* Your settings live in %APPDATA%\thefuck\settings.py.
* The source is at https://github.com/GekkeTovie/thefuck (MIT, fork of
  nvbn/thefuck).
