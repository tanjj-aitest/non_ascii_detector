"""Detector modules for different file types."""

from .base_detector import BaseDetector, DetectionResult
from .xpt_detector import XPTDetector
from .text_detector import TextDetector

__all__ = ['BaseDetector', 'DetectionResult', 'XPTDetector', 'TextDetector']
