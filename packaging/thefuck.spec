# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec for the standalone `thefuck` binary.

The rules are plain `.py` files that The Fuck imports *by path* at runtime
(`thefuck.corrector.get_rules_import_paths` looks next to `corrector.py`), so
they are not found by import analysis and have to be shipped as data. Without
the `datas` entry below the binary starts fine but knows no rules at all.
"""
import os

from PyInstaller.utils.hooks import collect_submodules

SPEC_DIR = os.path.dirname(os.path.abspath(SPEC))
ROOT = os.path.abspath(os.path.join(SPEC_DIR, '..'))

# The rules are imported from data files, so the import analysis never sees
# them. Their imports (`thefuck.specific.git`, `thefuck.specific.sudo`, ...)
# have to be collected explicitly, otherwise most rules fail to load.
HIDDEN_IMPORTS = collect_submodules('thefuck') + [
    'pyte', 'psutil', 'colorama', 'six', 'decorator']

a = Analysis(
    [os.path.join(SPEC_DIR, 'entry.py')],
    pathex=[ROOT],
    binaries=[],
    datas=[
        (os.path.join(ROOT, 'thefuck', 'rules'), os.path.join('thefuck', 'rules')),
    ],
    hiddenimports=HIDDEN_IMPORTS,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter', 'pydoc_data'],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='thefuck',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
