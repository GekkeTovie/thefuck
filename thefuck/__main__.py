"""Allows `python -m thefuck`, which is also what the Windows `fuck.cmd`
shim uses when the console script isn't on `PATH`."""
from .entrypoints.main import main

if __name__ == '__main__':
    main()
