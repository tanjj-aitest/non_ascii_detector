"""Text file detector module.

This module provides functionality to detect non-ASCII characters in text files.
"""

from typing import List, Optional
from pathlib import Path
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from .base_detector import BaseDetector, DetectionResult, DetectionError


class EncodingError(DetectionError):
    """Raised when file encoding cannot be determined."""
    pass


class TextDetector(BaseDetector):
    """Text file detector - detects non-ASCII characters in text files."""

    def detect(self, filepath: str) -> List[DetectionResult]:
        """Detect non-ASCII characters in text file.

        Scans file line by line and records lines containing non-ASCII characters.

        Args:
            filepath: Text file path

        Returns:
            List of detection results

        Raises:
            FileNotFoundError: If file doesn't exist
            EncodingError: If file cannot be decoded
        """
        if not Path(filepath).exists():
            raise FileNotFoundError(f"Text file not found: {filepath}")

        results = []

        # Read file content
        content = self._read_file_with_fallback(filepath)
        if content is None:
            raise EncodingError(f"Cannot decode file: {filepath}")

        # Detect line by line
        lines = content.split('\n')
        for line_no, line in enumerate(lines, start=1):
            detection_info = self.char_detector.detect_non_ascii(line)

            if detection_info.has_non_ascii:
                # Truncate line if too long
                truncated_line = line[:self.config.max_string_length] if len(line) > self.config.max_string_length else line

                result = self._create_result(
                    filepath=filepath,
                    error_level='FILESTR',
                    value=truncated_line,
                    line_number=line_no,
                    non_ascii_chars=detection_info.non_ascii_chars,
                    first_position=detection_info.first_position
                )
                if result:
                    results.append(result)

        return results

    def _read_file_with_fallback(self, filepath: str) -> Optional[str]:
        """Read file using multiple encodings with fallback.

        Args:
            filepath: File path

        Returns:
            File content string, or None if failed
        """
        encodings = [self.config.default_encoding] + self.config.fallback_encodings

        # Try each encoding
        for encoding in encodings:
            try:
                with open(filepath, 'r', encoding=encoding, errors='strict') as f:
                    return f.read()
            except (UnicodeDecodeError, LookupError):
                continue

        # Try with errors='replace' as last resort
        try:
            with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
                return f.read()
        except Exception:
            return None

    def _detect_encoding(self, filepath: str) -> str:
        """Detect file encoding (optional feature, requires chardet library).

        Args:
            filepath: File path

        Returns:
            Detected encoding name
        """
        try:
            import chardet

            with open(filepath, 'rb') as f:
                raw_data = f.read()
                result = chardet.detect(raw_data)
                return result['encoding']
        except ImportError:
            # chardet not available, return default
            return self.config.default_encoding
        except Exception:
            return self.config.default_encoding
