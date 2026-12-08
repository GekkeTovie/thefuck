import os
import sys
import msvcrt
from .. import const


def init_output():
    import colorama
    # `win_unicode_console` is an unmaintained shim that is only needed on
    # Python 2 and early Python 3, where `sys.stdout` isn't UTF-8 aware yet.
    # Importing it lazily means Python 3.6+ works without the package, which
    # matters for the frozen Windows builds.
    if sys.version_info < (3, 6):
        try:
            import win_unicode_console
        except ImportError:
            pass
        else:
            win_unicode_console.enable()
    colorama.init()


def get_key():
    ch = msvcrt.getwch()
    if ch in ('\x00', '\xe0'):  # arrow or function key prefix?
        ch = msvcrt.getwch()  # second call returns the actual key code

    if ch in const.KEY_MAPPING:
        return const.KEY_MAPPING[ch]
    if ch == 'H':
        return const.KEY_UP
    if ch == 'P':
        return const.KEY_DOWN

    return ch


def open_command(arg):
    return 'cmd /c start ' + arg


try:
    from pathlib import Path
except ImportError:
    from pathlib2 import Path


def _expanduser(self):
    return self.__class__(os.path.expanduser(str(self)))


# pathlib's expanduser fails on windows, see http://bugs.python.org/issue19776
Path.expanduser = _expanduser
