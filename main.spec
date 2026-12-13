# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['src/packaging_demo/main.py'],
    pathex=['src'],
    binaries=[],
    datas=[
        ('src/packaging_demo/assets', 'packaging_demo/assets'),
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
    name='packaging-demo',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    onefile=True
)
