"""Base detector module.

This module defines the base class and common interfaces for all file detectors.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, asdict
from typing import List, Optional
from pathlib import Path
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.char_detector import CharDetector


class DetectionError(Exception):
    """Raised when detection process encounters an error."""
    pass


@dataclass
class DetectionResult:
    """Detection result data class - unified detection result format."""
    filepath: str                      # File path
    filedir: str                       # File directory
    filename: str                      # File name
    error_level: str                   # Error level: DSLABEL/VARLABEL/VARVALUE/FILESTR
    value: str                         # Original value containing non-ASCII
    has_non_ascii: bool                # Whether contains non-ASCII
    non_ascii_chars: str               # Specific non-ASCII characters
    first_position: int                # First occurrence position

    # Optional fields (depending on detection type)
    line_number: Optional[int] = None      # Line number (text files)
    variable_name: Optional[str] = None    # Variable name (XPT files)
    row_number: Optional[int] = None       # Row number (XPT data values)
    dataset_name: Optional[str] = None     # Dataset name (XPT files)

    def to_dict(self) -> dict:
        """Convert to dictionary format.

        Returns:
            Dictionary representation of detection result
        """
        return asdict(self)


class BaseDetector(ABC):
    """Base detector class - defines common interface for all detectors."""

    def __init__(self, config):
        """Initialize base detector.

        Args:
            config: Configuration object
        """
        self.config = config
        self.char_detector = CharDetector(config.ascii_printable_range)

    @abstractmethod
    def detect(self, filepath: str) -> List[DetectionResult]:
        """Detect non-ASCII characters in file.

        Args:
            filepath: File path

        Returns:
            List of detection results

        Raises:
            FileNotFoundError: If file doesn't exist
            PermissionError: If no permission to read
            DetectionError: If detection process encounters error
        """
        pass

    def _create_result(
        self,
        filepath: str,
        error_level: str,
        value: str,
        **kwargs
    ) -> Optional[DetectionResult]:
        """Create detection result object.

        Args:
            filepath: File path
            error_level: Error level
            value: Value to detect
            **kwargs: Other optional parameters

        Returns:
            DetectionResult object, or None if no non-ASCII characters
        """
        # Detect non-ASCII characters
        detection_info = self.char_detector.detect_non_ascii(value)

        if not detection_info.has_non_ascii:
            return None

        # Get file info
        file_path = Path(filepath)

        # Extract optional parameters from kwargs
        non_ascii_chars = kwargs.pop('non_ascii_chars', detection_info.non_ascii_chars)
        first_position = kwargs.pop('first_position', detection_info.first_position)

        return DetectionResult(
            filepath=str(file_path),
            filedir=str(file_path.parent),
            filename=file_path.name,
            error_level=error_level,
            value=value,
            has_non_ascii=True,
            non_ascii_chars=non_ascii_chars,
            first_position=first_position,
            **kwargs
        )
