"""Non-ASCII Character Detector for e-sub packages.

A comprehensive tool for detecting non-ASCII characters in electronic submission packages.
"""

__version__ = '1.0.0'
__author__ = 'Jianjun TAN'

from .config import Config
from .main import NonASCIIDetector

__all__ = ['Config', 'NonASCIIDetector', '__version__']
