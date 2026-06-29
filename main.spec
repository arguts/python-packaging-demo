# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['src/GoonNet/main.py'],
    pathex=['src'],
    binaries=[],
    datas=[
        ('src/GoonNet/assets', 'GoonNet/assets'),
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='GoonNet',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    onefile=True
)
