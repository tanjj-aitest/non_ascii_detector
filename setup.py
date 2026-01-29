"""Setup configuration for non-ASCII character detector."""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / 'README.md'
long_description = readme_file.read_text(encoding='utf-8') if readme_file.exists() else ''

setup(
    name='non-ascii-detector',
    version='1.0.0',
    description='Detect non-ASCII characters in e-sub package files',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Jianjun TAN',
    author_email='tjjbj2009@hotmail.com',
    url='https://github.com/tanjj-aitest/non-ascii-detector',
    packages=find_packages(),
    install_requires=[
        'pandas>=1.5.0',
        'openpyxl>=3.0.0',
        'pyreadstat>=1.2.0',
        'PyYAML>=6.0',
    ],
    extras_require={
        'dev': ['pytest', 'black', 'flake8'],
        'optional': ['xport>=3.0.0', 'chardet>=5.0.0'],
    },
    entry_points={
        'console_scripts': [
            'detect-non-ascii=main:main',
            'detect-non-ascii-cli=ui.cli_interface:main',
        ],
    },
    python_requires='>=3.7',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Healthcare Industry',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    keywords='non-ascii character detection e-sub pharmaceutical',
)
