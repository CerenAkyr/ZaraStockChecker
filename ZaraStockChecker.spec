# -*- mode: python ; coding: utf-8 -*-

import sysconfig
from pathlib import Path


python_root = Path(sysconfig.get_paths()["stdlib"]).parent
python_stdlib = Path(sysconfig.get_paths()["stdlib"])
python_dlls = python_root / "DLLs"
tcl_root = python_root / "tcl"
tkinter_package = python_stdlib / "tkinter"

a = Analysis(
    ["gui.py"],
    pathex=[],
    binaries=[
        (str(python_dlls / "_tkinter.pyd"), "."),
        (str(python_dlls / "tcl86t.dll"), "."),
        (str(python_dlls / "tk86t.dll"), "."),
    ],
    datas=[
        ("Crystal.mp3", "."),
        ("config.json", "."),
        (str(tkinter_package), "tkinter"),
        (str(tcl_root / "tcl8.6"), "_tcl_data"),
        (str(tcl_root / "tk8.6"), "_tk_data"),
    ],
    hiddenimports=["tkinter", "_tkinter"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="ZaraStockChecker",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="ZaraStockChecker",
)

app = BUNDLE(
    coll,
    name="ZaraStockChecker.app",
    icon=None,
    bundle_identifier=None,
)
