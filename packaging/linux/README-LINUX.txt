The Fuck for Linux
==================

This folder contains everything you need. There is no Python and no compiler
required.

1. Unpack the zip.

2. Run the installer:

       ./install.sh

   That copies the `thefuck` binary to ~/.local/bin (override with
   PREFIX=/somewhere ./install.sh) and adds one marked block to ~/.bashrc,
   ~/.zshrc and/or the fish config, so `fuck` is available in new shells.

   Prefer doing it by hand? Then skip the hook:

       ./install.sh --no-hook
       eval "$(thefuck --alias)"     # add this to ~/.bashrc or ~/.zshrc

3. Open a new shell and type:

       fuck

Uninstall
---------

    ./install.sh --uninstall

That removes the shell hook again. The binary in ~/.local/bin and your settings
in ~/.config/thefuck are left alone; delete them by hand if you want them gone.

pip instead
-----------

A wheel is published with the same release:

    python3 -m pip install --user ./thefuck-*.whl
    # then add to ~/.bashrc or ~/.zshrc:
    eval "$(thefuck --alias)"

Notes
-----

* bash, zsh and fish work exactly like upstream The Fuck.
* Instant mode (`--enable-experimental-instant-mode`) is supported on bash and
  zsh, as before.
* The source is at https://github.com/GekkeTovie/thefuck (MIT, fork of
  nvbn/thefuck).
