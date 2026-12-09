# The Fuck — Windows support fork [![Build Status][workflow-badge]][workflow-link] [![MIT License][license-badge]](LICENSE.md)

*The Fuck* is a magnificent app, inspired by a [@liamosaur](https://twitter.com/liamosaur/)
[tweet](https://twitter.com/liamosaur/status/506975850596536320),
that corrects errors in previous console commands.

> **This is a fork of [nvbn/thefuck](https://github.com/nvbn/thefuck) that works
> on Windows.** It adds shell adapters for PowerShell 5.1, PowerShell 7 and
> `cmd.exe`, keeps bash, zsh, fish and tcsh working on Linux and macOS, and
> builds standalone binaries in GitHub Actions. The branch is `windows-support`;
> see [Differences from upstream](#differences-from-upstream).

Is *The Fuck* too slow? [Try the experimental instant mode!](#experimental-instant-mode)

[![gif with examples][examples-link]][examples-link]

More examples:

```bash
➜ apt-get install vim
E: Could not open lock file /var/lib/dpkg/lock - open (13: Permission denied)
E: Unable to lock the administration directory (/var/lib/dpkg/), are you root?

➜ fuck
sudo apt-get install vim [enter/↑/↓/ctrl+c]
[sudo] password for nvbn:
Reading package lists... Done
...
```

```bash
➜ git push
fatal: The current branch master has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin master


➜ fuck
git push --set-upstream origin master [enter/↑/↓/ctrl+c]
Counting objects: 9, done.
...
```

```bash
➜ puthon
No command 'puthon' found, did you mean:
 Command 'python' from package 'python-minimal' (main)
 Command 'python' from package 'python3' (main)
zsh: command not found: puthon

➜ fuck
python [enter/↑/↓/ctrl+c]
Python 3.4.2 (default, Oct  8 2014, 13:08:17)
...
```

```bash
➜ git brnch
git: 'brnch' is not a git command. See 'git --help'.

Did you mean this?
    branch

➜ fuck
git branch [enter/↑/↓/ctrl+c]
* master
```

```bash
➜ lein rpl
'rpl' is not a task. See 'lein help'.

Did you mean this?
         repl

➜ fuck
lein repl [enter/↑/↓/ctrl+c]
nREPL server started on port 54848 on host 127.0.0.1 - nrepl://127.0.0.1:54848
REPL-y 0.3.1
...
```

If you're not afraid of blindly running corrected commands, the
`require_confirmation` [settings](#settings) option can be disabled:

```bash
➜ apt-get install vim
E: Could not open lock file /var/lib/dpkg/lock - open (13: Permission denied)
E: Unable to lock the administration directory (/var/lib/dpkg/), are you root?

➜ fuck
sudo apt-get install vim
[sudo] password for nvbn:
Reading package lists... Done
...
```

## Contents

1. [How to install](#how-to-install)
2. [Windows: PowerShell 5.1, PowerShell 7 and cmd.exe](#windows-powershell-51-powershell-7-and-cmdexe)
3. [Git Bash and WSL](#git-bash-and-wsl)
4. [Linux and macOS](#linux-and-macos-bash-zsh-fish)
5. [Usage](#usage)
6. [Differences from upstream](#differences-from-upstream)
7. [Requirements](#requirements)
8. [Package managers and upstream packages](#package-managers-and-upstream-packages)
9. [How it works](#how-it-works)
10. [Creating your own rules](#creating-your-own-rules)
11. [Settings](#settings)
12. [Third party packages with rules](#third-party-packages-with-rules)
13. [Experimental instant mode](#experimental-instant-mode)
14. [Development](#development)
15. [License](#license-mit)

## How to install

A release holds one archive per platform. Each archive has a standalone binary,
so it needs **no Python and no compiler**. The `Release` workflow builds these
files:

| File | Content |
| --- | --- |
| `thefuck-windows-x86_64.zip` | `thefuck.exe`, `fuck.cmd`, `install.ps1`, `README.txt`, `LICENSE.md` |
| `thefuck-linux-x86_64.zip` | `thefuck`, `install.sh`, `README.txt`, `LICENSE.md` |
| `thefuck-*.whl` | the Python package |
| `SHA256SUMS.txt` | the checksum of each file above |

A `v*` tag push publishes them on the
[releases page](https://github.com/GekkeTovie/thefuck/releases). **No release
has been published yet.** Until the first tag, use an install that starts from a
checkout; each section below gives both ways.

[INSTALL.md](INSTALL.md) repeats these steps and adds the manual and uninstall
options.

### Windows (PowerShell 5.1, PowerShell 7 and cmd.exe)

1. Download `thefuck-windows-x86_64.zip` and unpack it, for example to
   `%LOCALAPPDATA%\thefuck`.
2. In PowerShell, from that folder:

   ```powershell
   .\install.ps1
   ```

   It adds the folder to your user `PATH` and puts one marked block in your
   `$PROFILE` that loads the `fuck` function. It needs no administrator rights,
   touches nothing else in your profile and is safe to run twice.
3. Open a new PowerShell **or** cmd.exe window and type `fuck`.

`cmd.exe` has no functions to hook, so there `fuck.cmd` (shipped in the same
folder, and on your `PATH` after step 2) *is* the alias. It runs the corrected
command with `call` in the current console, so `cd` and `set` stick. If you
prefer a doskey macro, run `doskey fuck=fuck.cmd $*` instead.

**Without a release, or with Python:** install from a checkout. This needs
Python 3.5 or newer and puts `thefuck.exe`, `fuck.cmd`, `fuck.bat` and
`fuck.ps1` in your per-user `Scripts` folder:

```powershell
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python -m pip install --user .
iex "$(thefuck --alias)"      # or add this line to $PROFILE yourself
```

`pip` warns you when that `Scripts` folder is not on `PATH`. From a checkout,
`scriptsuck.ps1` writes the profile block for you.

Uninstall:

```powershell
.\install.ps1 -Uninstall
```

### Git Bash and WSL

**Git Bash** is bash, so it takes the bash adapter:

```bash
eval "$(thefuck --alias)"     # add this line to ~/.bashrc
```

Open a new shell, or run `source ~/.bashrc`. A named alias works too:
`eval "$(thefuck --alias FUCK)"`. `thefuck` only has to be on `PATH`, and the
[Windows](#windows-powershell-51-powershell-7-and-cmdexe) install puts it there.
Instant mode stays bash/zsh-only.

**WSL** is a Linux system. Use the Linux steps below inside the distribution.
The Windows binary is not used there.

### Linux and macOS (bash, zsh, fish)

1. Download `thefuck-linux-x86_64.zip` and unpack it.
2. Run the installer:

   ```bash
   ./install.sh
   ```

   It copies the binary to `~/.local/bin` and adds one marked block to
   `~/.bashrc`, `~/.zshrc` and/or the fish config.
3. Open a new shell and type `fuck`.

Uninstall:

```bash
./install.sh --uninstall
```

Prefer pip? Every release also ships a wheel:

```bash
python3 -m pip install --user ./thefuck-*.whl
eval "$(thefuck --alias)"   # add this to ~/.bashrc or ~/.zshrc
```

On fish the last line is `thefuck --alias | source`.

macOS has no binary. Use the same `pip` commands, with the wheel or a checkout.

From a checkout:

```bash
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python3 -m pip install --user .
eval "$(thefuck --alias)"
```

### Anything else

`pip install thefuck` installs **upstream** *The Fuck* from PyPI, without the
Windows work. The distro packages below do the same. Install from a checkout to
get this fork.

##### [Back to Contents](#contents)

## Usage

Make a mistake, then type `fuck`:

```bash
➜ git stauts
git: 'stauts' is not a git command. See 'git --help'.

➜ fuck
git status [enter/↑/↓/ctrl+c]
```

The alias name is yours to pick. `thefuck --alias NAME` prints the block for the
current shell with that name:

```bash
eval "$(thefuck --alias FUCK)"
```

```powershell
iex "$(thefuck --alias FUCK)"
```

`cmd.exe` ignores the name, because there `fuck.cmd` itself is the alias. Rename
the batch file, or use a doskey macro, when you want a different word.

Options:

* `fuck -y` (also `--yeah` and `--hard`) runs the command without confirmation;
* `fuck -r` repeats until the command succeeds;
* `fuck -d` (or `THEFUCK_DEBUG=true`) shows what the rules do.

Settings live in `%APPDATA%\thefuck\settings.py` on Windows and in
`$XDG_CONFIG_HOME/thefuck/settings.py` (usually `~/.config/thefuck/settings.py`)
on Linux and macOS. See [Settings](#settings).

##### [Back to Contents](#contents)

## Differences from upstream

New shells:

* PowerShell 5.1 and 7 (`pwsh`) get a real function. It reads the newest history
  entry that is not the alias, so two `fuck` calls in a row both work. It applies
  the fix with `Invoke-Expression`, so `cd` and `$env:` changes stay.
* `cmd.exe` gets `fuck.cmd`: the batch file reads `doskey /history` and runs the
  fix with `call` in the same console.
* Git Bash takes the bash adapter. Linux and macOS keep bash, zsh, fish and tcsh.

Changed behaviour:

* Commands are split with the rules of the shell. Windows shells do not treat a
  backslash as an escape, so `C:\Users\me` stays one argument.
* A command is run again with the interpreter of the current shell
  (`powershell.exe`, `pwsh` or `cmd /c`), not with `shell=True`.
* Windows keeps its settings in `%APPDATA%\thefuck`, not in `~/.config`.
* `python -m thefuck` works; the Windows shims use it.
* `win_unicode_console` is imported only below Python 3.6.

Extra rules, Windows only: `cd_drive`, `choco_unknown_command`,
`del_directory`, `ipconfig_flush_dns`, `pip_on_windows`, `python_on_windows`,
`windows_unix_command` and `winget_unknown_command`. The list under
[Windows specific rules](#windows-specific-rules) says what each one does.

Build and test:

* `packaging/thefuck.spec` builds a standalone binary with PyInstaller.
* `.github/workflows/release.yml` builds the two archives, the wheel and
  `SHA256SUMS.txt`, and publishes them on a `v*` tag push.
* `.github/workflows/test.yml` has a `windows-shells` job that tests the Windows
  adapters and runs the hooks in child shells.

##### [Back to Contents](#contents)

## Requirements

For an install from source:

- python (3.5+)
- pip
- python-dev

A release archive and the wheel need none of this on the target machine: the
archive holds a frozen binary.

##### [Back to Contents](#contents)

## Package managers and upstream packages

These install **upstream** *The Fuck*, without the Windows work. Use one only
when you know that is what you want.

On macOS or Linux, you can install *The Fuck* via [Homebrew][homebrew]:

```bash
brew install thefuck
```

On Ubuntu / Mint, install *The Fuck* with the following commands:
```bash
sudo apt update
sudo apt install python3-dev python3-pip python3-setuptools
pip3 install thefuck --user
```

On FreeBSD, install *The Fuck* with the following commands:
```bash
pkg install thefuck
```

On ChromeOS, install *The Fuck* using [chromebrew](https://github.com/skycocker/chromebrew) with the following command:
```bash
crew install thefuck
```

On Arch based systems, install *The Fuck* with the following command:
```
sudo pacman -S thefuck
```

On other systems, install *The Fuck*  by using `pip`:

```bash
pip install thefuck
```

[Alternatively, you may use an OS package manager (OS X, Ubuntu, Arch).](https://github.com/nvbn/thefuck/wiki/Installation)

<a href='#manual-installation' name='manual-installation'>#</a>
It is recommended that you place this command in your `.bash_profile`,
`.bashrc`, `.zshrc` or other startup script:

```bash
eval $(thefuck --alias)
# You can use whatever you want as an alias, like for Mondays:
eval $(thefuck --alias FUCK)
```

[Or in your shell config (Bash, Zsh, Fish, Powershell, tcsh).](https://github.com/nvbn/thefuck/wiki/Shell-aliases)

Changes are only available in a new shell session. To make changes immediately
available, run `source ~/.bashrc` (or your shell config file like `.zshrc`).

To run fixed commands without confirmation, use the `--yeah` option (or just `-y` for short, or `--hard` if you're especially frustrated):

```bash
fuck --yeah
```

To fix commands recursively until succeeding, use the `-r` option:

```bash
fuck -r
```

##### [Back to Contents](#contents)

## Updating

From a release, unpack the newer archive and run its installer again. Both
installers replace their own block and leave the rest of the file alone.

From a checkout:

```bash
git pull
python3 -m pip install --user --upgrade .
```

`pip3 install thefuck --upgrade` upgrades the upstream package, not this fork.

**Note: Alias functionality was changed in v1.34 of *The Fuck***

## Uninstall

From a release, run the installer with its uninstall switch:

```powershell
.\install.ps1 -Uninstall
```

```bash
./install.sh --uninstall
```

By hand: erase or comment the *thefuck* lines in your shell config, then use
your package manager (brew, pip3, pkg, crew, pip) to remove the binary.

## How it works

*The Fuck* attempts to match the previous command with a rule. If a match is
found, a new command is created using the matched rule and executed. The
following rules are enabled by default:

* `adb_unknown_command` &ndash; fixes misspelled commands like `adb logcta`;
* `ag_literal` &ndash; adds `-Q` to `ag` when suggested;
* `aws_cli` &ndash; fixes misspelled commands like `aws dynamdb scan`;
* `az_cli` &ndash; fixes misspelled commands like `az providers`;
* `cargo` &ndash; runs `cargo build` instead of `cargo`;
* `cargo_no_command` &ndash; fixes wrong commands like `cargo buid`;
* `cat_dir` &ndash; replaces `cat` with `ls` when you try to `cat` a directory;
* `cd_correction` &ndash; spellchecks and corrects failed cd commands;
* `cd_cs` &ndash; changes `cs` to `cd`;
* `cd_mkdir` &ndash; creates directories before cd'ing into them;
* `cd_parent` &ndash; changes `cd..` to `cd ..`;
* `chmod_x` &ndash; adds execution bit;
* `choco_install` &ndash; appends common suffixes for chocolatey packages;
* `composer_not_command` &ndash; fixes composer command name;
* `conda_mistype` &ndash; fixes conda commands;
* `cp_create_destination` &ndash; creates a new directory when you attempt to `cp` or `mv` to a non-existent one
* `cp_omitting_directory` &ndash; adds `-a` when you `cp` directory;
* `cpp11` &ndash; adds missing `-std=c++11` to `g++` or `clang++`;
* `dirty_untar` &ndash; fixes `tar x` command that untarred in the current directory;
* `dirty_unzip` &ndash; fixes `unzip` command that unzipped in the current directory;
* `django_south_ghost` &ndash; adds `--delete-ghost-migrations` to failed because ghosts django south migration;
* `django_south_merge` &ndash; adds `--merge` to inconsistent django south migration;
* `docker_login` &ndash; executes a `docker login` and repeats the previous command;
* `docker_not_command` &ndash; fixes wrong docker commands like `docker tags`;
* `docker_image_being_used_by_container` &dash; removes the container that is using the image before removing the image;
* `dry` &ndash; fixes repetitions like `git git push`;
* `fab_command_not_found` &ndash; fixes misspelled fabric commands;
* `fix_alt_space` &ndash; replaces Alt+Space with Space character;
* `fix_file` &ndash; opens a file with an error in your `$EDITOR`;
* `gem_unknown_command` &ndash; fixes wrong `gem` commands;
* `git_add` &ndash; fixes *"pathspec 'foo' did not match any file(s) known to git."*;
* `git_add_force` &ndash; adds `--force` to `git add <pathspec>...` when paths are .gitignore'd;
* `git_bisect_usage` &ndash; fixes `git bisect strt`, `git bisect goood`, `git bisect rset`, etc. when bisecting;
* `git_branch_delete` &ndash; changes `git branch -d` to `git branch -D`;
* `git_branch_delete_checked_out` &ndash; changes `git branch -d` to `git checkout master && git branch -D` when trying to delete a checked out branch;
* `git_branch_exists` &ndash; offers `git branch -d foo`, `git branch -D foo` or `git checkout foo` when creating a branch that already exists;
* `git_branch_list` &ndash; catches `git branch list` in place of `git branch` and removes created branch;
* `git_branch_0flag` &ndash; fixes commands such as `git branch 0v` and `git branch 0r` removing the created branch;
* `git_checkout` &ndash; fixes branch name or creates new branch;
* `git_clone_git_clone` &ndash; replaces `git clone git clone ...` with `git clone ...`
* `git_clone_missing` &ndash; adds `git clone` to URLs that appear to link to a git repository.
* `git_commit_add` &ndash; offers `git commit -a ...` or `git commit -p ...` after previous commit if it failed because nothing was staged;
* `git_commit_amend` &ndash; offers `git commit --amend` after previous commit;
* `git_commit_reset` &ndash; offers `git reset HEAD~` after previous commit;
* `git_diff_no_index` &ndash; adds `--no-index` to previous `git diff` on untracked files;
* `git_diff_staged` &ndash; adds `--staged` to previous `git diff` with unexpected output;
* `git_fix_stash` &ndash; fixes `git stash` commands (misspelled subcommand and missing `save`);
* `git_flag_after_filename` &ndash; fixes `fatal: bad flag '...' after filename`
* `git_help_aliased` &ndash; fixes `git help <alias>` commands replacing <alias> with the aliased command;
* `git_hook_bypass` &ndash; adds `--no-verify` flag previous to `git am`, `git commit`, or `git push` command;
* `git_lfs_mistype` &ndash; fixes mistyped `git lfs <command>` commands;
* `git_main_master` &ndash; fixes incorrect branch name between `main` and `master`
* `git_merge` &ndash; adds remote to branch names;
* `git_merge_unrelated` &ndash; adds `--allow-unrelated-histories` when required
* `git_not_command` &ndash; fixes wrong git commands like `git brnch`;
* `git_pull` &ndash; sets upstream before executing previous `git pull`;
* `git_pull_clone` &ndash; clones instead of pulling when the repo does not exist;
* `git_pull_uncommitted_changes` &ndash; stashes changes before pulling and pops them afterwards;
* `git_push` &ndash; adds `--set-upstream origin $branch` to previous failed `git push`;
* `git_push_different_branch_names` &ndash; fixes pushes when local branch name does not match remote branch name;
* `git_push_pull` &ndash; runs `git pull` when `push` was rejected;
* `git_push_without_commits` &ndash; creates an initial commit if you forget and only `git add .`, when setting up a new project;
* `git_rebase_no_changes` &ndash; runs `git rebase --skip` instead of `git rebase --continue` when there are no changes;
* `git_remote_delete` &ndash; replaces `git remote delete remote_name` with `git remote remove remote_name`;
* `git_rm_local_modifications` &ndash; adds `-f` or `--cached` when you try to `rm` a locally modified file;
* `git_rm_recursive` &ndash; adds `-r` when you try to `rm` a directory;
* `git_rm_staged` &ndash;  adds `-f` or `--cached` when you try to `rm` a file with staged changes
* `git_rebase_merge_dir` &ndash; offers `git rebase (--continue | --abort | --skip)` or removing the `.git/rebase-merge` dir when a rebase is in progress;
* `git_remote_seturl_add` &ndash; runs `git remote add` when `git remote set_url` on nonexistent remote;
* `git_stash` &ndash; stashes your local modifications before rebasing or switching branch;
* `git_stash_pop` &ndash; adds your local modifications before popping stash, then resets;
* `git_tag_force` &ndash; adds `--force` to `git tag <tagname>` when the tag already exists;
* `git_two_dashes` &ndash; adds a missing dash to commands like `git commit -amend` or `git rebase -continue`;
* `go_run` &ndash; appends `.go` extension when compiling/running Go programs;
* `go_unknown_command` &ndash; fixes wrong `go` commands, for example `go bulid`;
* `gradle_no_task` &ndash; fixes not found or ambiguous `gradle` task;
* `gradle_wrapper` &ndash; replaces `gradle` with `./gradlew`;
* `grep_arguments_order` &ndash; fixes `grep` arguments order for situations like `grep -lir . test`;
* `grep_recursive` &ndash; adds `-r` when you try to `grep` directory;
* `grunt_task_not_found` &ndash; fixes misspelled `grunt` commands;
* `gulp_not_task` &ndash; fixes misspelled `gulp` tasks;
* `has_exists_script` &ndash; prepends `./` when script/binary exists;
* `heroku_multiple_apps` &ndash; adds `--app <app>` to `heroku` commands like `heroku pg`;
* `heroku_not_command` &ndash; fixes wrong `heroku` commands like `heroku log`;
* `history` &ndash; tries to replace command with the most similar command from history;
* `hostscli` &ndash; tries to fix `hostscli` usage;
* `ifconfig_device_not_found` &ndash; fixes wrong device names like `wlan0` to `wlp2s0`;
* `java` &ndash; removes `.java` extension when running Java programs;
* `javac` &ndash; appends missing `.java` when compiling Java files;
* `lein_not_task` &ndash; fixes wrong `lein` tasks like `lein rpl`;
* `long_form_help` &ndash; changes `-h` to `--help` when the short form version is not supported
* `ln_no_hard_link` &ndash; catches hard link creation on directories, suggest symbolic link;
* `ln_s_order` &ndash; fixes `ln -s` arguments order;
* `ls_all` &ndash; adds `-A` to `ls` when output is empty;
* `ls_lah` &ndash; adds `-lah` to `ls`;
* `man` &ndash; changes manual section;
* `man_no_space` &ndash; fixes man commands without spaces, for example `mandiff`;
* `mercurial` &ndash; fixes wrong `hg` commands;
* `missing_space_before_subcommand` &ndash; fixes command with missing space like `npminstall`;
* `mkdir_p` &ndash; adds `-p` when you try to create a directory without a parent;
* `mvn_no_command` &ndash; adds `clean package` to `mvn`;
* `mvn_unknown_lifecycle_phase` &ndash; fixes misspelled life cycle phases with `mvn`;
* `npm_missing_script` &ndash; fixes `npm` custom script name in `npm run-script <script>`;
* `npm_run_script` &ndash; adds missing `run-script` for custom `npm` scripts;
* `npm_wrong_command` &ndash; fixes wrong npm commands like `npm urgrade`;
* `no_command` &ndash; fixes wrong console commands, for example `vom/vim`;
* `no_such_file` &ndash; creates missing directories with `mv` and `cp` commands;
* `omnienv_no_such_command` &ndash; fixes wrong commands for `goenv`, `nodenv`, `pyenv` and `rbenv` (eg.: `pyenv isntall` or `goenv list`);
* `open` &ndash; either prepends `http://` to address passed to `open` or creates a new file or directory and passes it to `open`;
* `pip_install` &ndash; fixes permission issues with `pip install` commands by adding `--user` or prepending `sudo` if necessary;
* `pip_unknown_command` &ndash; fixes wrong `pip` commands, for example `pip instatl/pip install`;
* `php_s` &ndash; replaces `-s` by `-S` when trying to run a local php server;
* `port_already_in_use` &ndash; kills process that bound port;
* `prove_recursively` &ndash; adds `-r` when called with directory;
* `python_command` &ndash; prepends `python` when you try to run non-executable/without `./` python script;
* `python_execute` &ndash; appends missing `.py` when executing Python files;
* `python_module_error` &ndash; fixes ModuleNotFoundError by trying to `pip install` that module;
* `quotation_marks` &ndash; fixes uneven usage of `'` and `"` when containing args';
* `path_from_history` &ndash; replaces not found path with a similar absolute path from history;
* `rails_migrations_pending` &ndash; runs pending migrations;
* `react_native_command_unrecognized` &ndash; fixes unrecognized `react-native` commands;
* `remove_shell_prompt_literal` &ndash; removes leading shell prompt symbol `$`, common when copying commands from documentations;
* `remove_trailing_cedilla` &ndash; removes trailing cedillas `ç`, a common typo for European keyboard layouts;
* `rm_dir` &ndash; adds `-rf` when you try to remove a directory;
* `scm_correction` &ndash; corrects wrong scm like `hg log` to `git log`;
* `sed_unterminated_s` &ndash; adds missing '/' to `sed`'s `s` commands;
* `sl_ls` &ndash; changes `sl` to `ls`;
* `ssh_known_hosts` &ndash; removes host from `known_hosts` on warning;
* `sudo` &ndash; prepends `sudo` to the previous command if it failed because of permissions;
* `sudo_command_from_user_path` &ndash; runs commands from users `$PATH` with `sudo`;
* `switch_lang` &ndash; switches command from your local layout to en;
* `systemctl` &ndash; correctly orders parameters of confusing `systemctl`;
* `terraform_init.py` &ndash; runs `terraform init` before plan or apply;
* `terraform_no_command.py` &ndash; fixes unrecognized `terraform` commands;
* `test.py` &ndash; runs `pytest` instead of `test.py`;
* `touch` &ndash; creates missing directories before "touching";
* `tsuru_login` &ndash; runs `tsuru login` if not authenticated or session expired;
* `tsuru_not_command` &ndash; fixes wrong `tsuru` commands like `tsuru shell`;
* `tmux` &ndash; fixes `tmux` commands;
* `unknown_command` &ndash; fixes hadoop hdfs-style "unknown command", for example adds missing '-' to the command on `hdfs dfs ls`;
* `unsudo` &ndash; removes `sudo` from previous command if a process refuses to run on superuser privilege.
* `vagrant_up` &ndash; starts up the vagrant instance;
* `whois` &ndash; fixes `whois` command;
* `workon_doesnt_exists` &ndash; fixes `virtualenvwrapper` env name os suggests to create new.
* `wrong_hyphen_before_subcommand` &ndash; removes an improperly placed hyphen (`apt-install` -> `apt install`, `git-log` -> `git log`, etc.)
* `yarn_alias` &ndash; fixes aliased `yarn` commands like `yarn ls`;
* `yarn_command_not_found` &ndash; fixes misspelled `yarn` commands;
* `yarn_command_replaced` &ndash; fixes replaced `yarn` commands;
* `yarn_help` &ndash; makes it easier to open `yarn` documentation;

##### [Back to Contents](#contents)

The following rules are enabled by default on specific platforms only:

* `apt_get` &ndash; installs app from apt if it not installed (requires `python-commandnotfound` / `python3-commandnotfound`);
* `apt_get_search` &ndash; changes trying to search using `apt-get` with searching using `apt-cache`;
* `apt_invalid_operation` &ndash; fixes invalid `apt` and `apt-get` calls, like `apt-get isntall vim`;
* `apt_list_upgradable` &ndash; helps you run `apt list --upgradable` after `apt update`;
* `apt_upgrade` &ndash; helps you run `apt upgrade` after `apt list --upgradable`;
* `brew_cask_dependency` &ndash; installs cask dependencies;
* `brew_install` &ndash; fixes formula name for `brew install`;
* `brew_reinstall` &ndash; turns `brew install <formula>` into `brew reinstall <formula>`;
* `brew_link` &ndash; adds `--overwrite --dry-run` if linking fails;
* `brew_uninstall` &ndash; adds `--force` to `brew uninstall` if multiple versions were installed;
* `brew_unknown_command` &ndash; fixes wrong brew commands, for example `brew docto/brew doctor`;
* `brew_update_formula` &ndash; turns `brew update <formula>` into `brew upgrade <formula>`;
* `dnf_no_such_command` &ndash; fixes mistyped DNF commands;
* `nixos_cmd_not_found` &ndash; installs apps on NixOS;
* `pacman` &ndash; installs app with `pacman` if it is not installed (uses `yay`, `pikaur` or `yaourt` if available);
* `pacman_invalid_option` &ndash; replaces lowercase `pacman` options with uppercase.
* `pacman_not_found` &ndash; fixes package name with `pacman`, `yay`, `pikaur` or `yaourt`.
* `yum_invalid_operation` &ndash; fixes invalid `yum` calls, like `yum isntall vim`;

The following commands are bundled with *The Fuck*, but are not enabled by
default:

* `git_push_force` &ndash; adds `--force-with-lease` to a `git push` (may conflict with `git_push_pull`);
* `rm_root` &ndash; adds `--no-preserve-root` to `rm -rf /` command.

##### [Back to Contents](#contents)

### Windows specific rules

* `cd_drive` &ndash; adds `/d` when `cd` targets a path on another drive;
* `choco_unknown_command` &ndash; fixes wrong `choco` commands like `choco instal`;
* `del_directory` &ndash; replaces `del` with `rmdir /s /q` when the target is a directory;
* `ipconfig_flush_dns` &ndash; flushes the DNS cache before retrying a host that didn't resolve;
* `pip_on_windows` &ndash; replaces `pip` with `py -m pip` when pip isn't on `PATH`;
* `python_on_windows` &ndash; replaces `python` with the `py` launcher;
* `windows_unix_command` &ndash; maps Unix commands to cmd builtins, like `ls` to `dir`;
* `winget_unknown_command` &ndash; fixes wrong `winget` commands like `winget instal`;

## Creating your own rules

To add your own rule, create a file named `your-rule-name.py`
in `~/.config/thefuck/rules`. The rule file must contain two functions:

```python
match(command: Command) -> bool
get_new_command(command: Command) -> str | list[str]
```

Additionally, rules can contain optional functions:

```python
side_effect(old_command: Command, fixed_command: str) -> None
```
Rules can also contain the optional variables `enabled_by_default`, `requires_output` and `priority`.

`Command` has three attributes: `script`, `output` and `script_parts`.
Your rule should not change `Command`.


**Rules api changed in 3.0:** To access a rule's settings, import it with
 `from thefuck.conf import settings`

`settings` is a special object assembled from `~/.config/thefuck/settings.py`,
and values from env ([see more below](#settings)).

A simple example rule for running a script with `sudo`:

```python
def match(command):
    return ('permission denied' in command.output.lower()
            or 'EACCES' in command.output)


def get_new_command(command):
    return 'sudo {}'.format(command.script)

# Optional:
enabled_by_default = True

def side_effect(command, fixed_command):
    subprocess.call('chmod 777 .', shell=True)

priority = 1000  # Lower first, default is 1000

requires_output = True
```

[More examples of rules](https://github.com/nvbn/thefuck/tree/master/thefuck/rules),
[utility functions for rules](https://github.com/nvbn/thefuck/tree/master/thefuck/utils.py),
[app/os-specific helpers](https://github.com/nvbn/thefuck/tree/master/thefuck/specific/).

##### [Back to Contents](#contents)

## Settings

Several *The Fuck* parameters can be changed in the file `$XDG_CONFIG_HOME/thefuck/settings.py`
(`$XDG_CONFIG_HOME` defaults to `~/.config`):

* `rules` &ndash; list of enabled rules, by default `thefuck.const.DEFAULT_RULES`;
* `exclude_rules` &ndash; list of disabled rules, by default `[]`;
* `require_confirmation` &ndash; requires confirmation before running new command, by default `True`;
* `wait_command` &ndash; the max amount of time in seconds for getting previous command output;
* `no_colors` &ndash; disable colored output;
* `priority` &ndash; dict with rules priorities, rule with lower `priority` will be matched first;
* `debug` &ndash; enables debug output, by default `False`;
* `history_limit` &ndash; the numeric value of how many history commands will be scanned, like `2000`;
* `alter_history` &ndash; push fixed command to history, by default `True`;
* `wait_slow_command` &ndash; max amount of time in seconds for getting previous command output if it in `slow_commands` list;
* `slow_commands` &ndash; list of slow commands;
* `num_close_matches` &ndash; the maximum number of close matches to suggest, by default `3`.
* `excluded_search_path_prefixes` &ndash; path prefixes to ignore when searching for commands, by default `[]`.

An example of `settings.py`:

```python
rules = ['sudo', 'no_command']
exclude_rules = ['git_push']
require_confirmation = True
wait_command = 10
no_colors = False
priority = {'sudo': 100, 'no_command': 9999}
debug = False
history_limit = 9999
wait_slow_command = 20
slow_commands = ['react-native', 'gradle']
num_close_matches = 5
```

Or via environment variables:

* `THEFUCK_RULES` &ndash; list of enabled rules, like `DEFAULT_RULES:rm_root` or `sudo:no_command`;
* `THEFUCK_EXCLUDE_RULES` &ndash; list of disabled rules, like `git_pull:git_push`;
* `THEFUCK_REQUIRE_CONFIRMATION` &ndash; require confirmation before running new command, `true/false`;
* `THEFUCK_WAIT_COMMAND` &ndash; the max amount of time in seconds for getting previous command output;
* `THEFUCK_NO_COLORS` &ndash; disable colored output, `true/false`;
* `THEFUCK_PRIORITY` &ndash; priority of the rules, like `no_command=9999:apt_get=100`,
rule with lower `priority` will be matched first;
* `THEFUCK_DEBUG` &ndash; enables debug output, `true/false`;
* `THEFUCK_HISTORY_LIMIT` &ndash; how many history commands will be scanned, like `2000`;
* `THEFUCK_ALTER_HISTORY` &ndash; push fixed command to history `true/false`;
* `THEFUCK_WAIT_SLOW_COMMAND` &ndash; the max amount of time in seconds for getting previous command output if it in `slow_commands` list;
* `THEFUCK_SLOW_COMMANDS` &ndash; list of slow commands, like `lein:gradle`;
* `THEFUCK_NUM_CLOSE_MATCHES` &ndash; the maximum number of close matches to suggest, like `5`.
* `THEFUCK_EXCLUDED_SEARCH_PATH_PREFIXES` &ndash; path prefixes to ignore when searching for commands, by default `[]`.

For example:

```bash
export THEFUCK_RULES='sudo:no_command'
export THEFUCK_EXCLUDE_RULES='git_pull:git_push'
export THEFUCK_REQUIRE_CONFIRMATION='true'
export THEFUCK_WAIT_COMMAND=10
export THEFUCK_NO_COLORS='false'
export THEFUCK_PRIORITY='no_command=9999:apt_get=100'
export THEFUCK_HISTORY_LIMIT='2000'
export THEFUCK_NUM_CLOSE_MATCHES='5'
```

##### [Back to Contents](#contents)

## Third-party packages with rules

If you'd like to make a specific set of non-public rules, but would still like
to share them with others, create a package named `thefuck_contrib_*` with
the following structure:

```
thefuck_contrib_foo
  thefuck_contrib_foo
    rules
      __init__.py
      *third-party rules*
    __init__.py
    *third-party-utils*
  setup.py
```

*The Fuck* will find rules located in the `rules` module.

##### [Back to Contents](#contents)

## Experimental instant mode

The default behavior of *The Fuck* requires time to re-run previous commands.
When in instant mode, *The Fuck* saves time by logging output with [script](https://en.wikipedia.org/wiki/Script_(Unix)),
then reading the log.

[![gif with instant mode][instant-mode-gif-link]][instant-mode-gif-link]

Currently, instant mode only supports Python 3 with bash or zsh. zsh's autocorrect function also needs to be disabled in order for thefuck to work properly.

To enable instant mode, add `--enable-experimental-instant-mode`
to the alias initialization in `.bashrc`, `.bash_profile` or `.zshrc`.

For example:

```bash
eval $(thefuck --alias --enable-experimental-instant-mode)
```

##### [Back to Contents](#contents)

## Development

The tests run on Windows, Linux and macOS. On Windows:

```powershell
git clone -b windows-support https://github.com/GekkeTovie/thefuck
cd thefuck
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
```

Run the unit tests of the shells and the rules:

```powershell
python -m pytest -q --capture=sys tests/shells tests/rules
```

Run the hooks in real child shells:

```powershell
python -m pytest -q --capture=sys tests/functional/test_windows_shells.py --enable-functional
```

Notes:

* `pytest-docker-pexpect` is in `requirements.txt`, and
  `tests/functional/conftest.py` imports it, so install the whole requirements
  file and not only `pytest`.
* The functional test starts PowerShell 5.1 (`powershell.exe`) and PowerShell 7
  (`pwsh`), and skips the ones that are not installed.
* It writes to a temporary `APPDATA`, `USERPROFILE` and `TEMP`, so your own
  profile, settings and history are not touched.
* `flake8` is the linter, and `tox.ini` holds its settings.

How the release workflow works (`.github/workflows/release.yml`):

1. A `v*` tag push starts it. A manual run stays a dry run unless `dry_run` is
   switched off.
2. Each OS builds the binary with PyInstaller from `packaging/thefuck.spec`, then
   runs a smoke test: `thefuck 'git stauts'` must print `git status`.
3. Windows also runs the binary with no Python on `PATH`.
4. The jobs make the two archives, a wheel and `SHA256SUMS.txt`. The release job
   publishes them with generated release notes.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the rules of this project.

## License MIT
Project License can be found [here](LICENSE.md).


[version-badge]:   https://img.shields.io/pypi/v/thefuck.svg?label=version
[version-link]:    https://pypi.python.org/pypi/thefuck/
[workflow-badge]:  https://github.com/GekkeTovie/thefuck/actions/workflows/test.yml/badge.svg?branch=windows-support
[workflow-link]:   https://github.com/GekkeTovie/thefuck/actions/workflows/test.yml
[coverage-badge]:  https://img.shields.io/coveralls/nvbn/thefuck.svg
[coverage-link]:   https://coveralls.io/github/nvbn/thefuck
[license-badge]:   https://img.shields.io/badge/license-MIT-007EC7.svg
[examples-link]:   https://raw.githubusercontent.com/nvbn/thefuck/master/example.gif
[instant-mode-gif-link]:   https://raw.githubusercontent.com/nvbn/thefuck/master/example_instant_mode.gif
[homebrew]:        https://brew.sh/

##### [Back to Contents](#contents)
