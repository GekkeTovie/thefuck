# Changelog

Notable changes to this fork. The version follows the upstream package, with a
patch number for the Windows work.

## 3.32.1

- Windows support: PowerShell 5.1, PowerShell 7 and cmd.exe hooks, plus Git Bash.
  Linux and macOS keep the behaviour of upstream.
- The Release workflow builds standalone Windows and Linux archives, a wheel and
  `SHA256SUMS.txt`.
- New install docs: a per-platform README and a longer `INSTALL.md`, with the
  uninstall steps.
- CI: `actions/cache` moved to v4, the Windows hook job installs
  `pytest-docker-pexpect`, and the Python 2.7/3.6 job reports without blocking.

## 3.32

- Upstream The Fuck 3.32.
