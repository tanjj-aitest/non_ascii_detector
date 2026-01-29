# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Non-ASCII Character Detector (Interactive CLI version)
This creates a single executable file with interactive user interface.

Usage:
    pyinstaller build_interactive.spec
"""

import sys
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

block_cipher = None

# Collect all data files
datas = [
    ('config.yaml', '.'),
    ('README.md', '.'),
    ('QUICKSTART.md', '.'),
]

# Collect hidden imports
hiddenimports = [
    'pandas',
    'openpyxl',
    'pyreadstat',
    'yaml',
    'numpy',
    'numpy.core',
    'numpy.core._methods',
    'numpy.lib.format',
    'pandas._libs',
    'pandas._libs.tslibs',
    'pandas._libs.tslibs.base',
    'openpyxl.cell._writer',
    # Project modules
    'config',
    'config.config',
    'core',
    'core.char_detector',
    'core.file_scanner',
    'detectors',
    'detectors.base_detector',
    'detectors.xpt_detector',
    'detectors.text_detector',
    'exporters',
    'exporters.excel_exporter',
    'utils',
    'utils.char_utils',
    'utils.file_utils',
    'main',
]

# Add all submodules
hiddenimports += collect_submodules('pandas')
hiddenimports += collect_submodules('openpyxl')
hiddenimports += collect_submodules('pyreadstat')

a = Analysis(
    ['ui/cli_interface.py'],
    pathex=['.', 'config', 'core', 'detectors', 'exporters', 'utils', 'ui'],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'scipy',
        'IPython',
        'notebook',
        'tkinter',
        'PyQt5',
        'PySide2',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='NonASCIIDetector-Interactive',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon='icon.ico' if you have an icon file
)
