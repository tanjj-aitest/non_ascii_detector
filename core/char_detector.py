"""Character detection core module.

This module provides core logic for detecting non-ASCII characters in text.
"""

from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class DetectionInfo:
    """Character detection result information."""
    has_non_ascii: bool           # Whether contains non-ASCII characters
    non_ascii_chars: str          # All non-ASCII characters (deduplicated)
    first_position: int           # Position of first non-ASCII character (-1 if none)
    total_count: int              # Total count of non-ASCII characters
    char_positions: List[int]     # List of all non-ASCII character positions


class CharDetector:
    """Character detector - core character detection logic."""

    def __init__(self, ascii_range: Tuple[int, int] = (32, 127)):
        """Initialize character detector.

        Args:
            ascii_range: Tuple of (min, max) ASCII values for printable characters
        """
        self.ascii_min, self.ascii_max = ascii_range

    def is_ascii_printable(self, char: str) -> bool:
        """Check if character is printable ASCII.

        Args:
            char: Single character

        Returns:
            True if character is printable ASCII, False otherwise
        """
        if not char:
            return True
        return self.ascii_min <= ord(char) <= self.ascii_max

    def detect_non_ascii(self, text: str) -> DetectionInfo:
        """Detect non-ASCII characters in text.

        Args:
            text: Text to detect

        Returns:
            DetectionInfo object containing detection results
        """
        if not text:
            return DetectionInfo(
                has_non_ascii=False,
                non_ascii_chars='',
                first_position=-1,
                total_count=0,
                char_positions=[]
            )

        non_ascii_chars_set = set()
        char_positions = []
        first_position = -1

        for i, char in enumerate(text):
            if not self.is_ascii_printable(char):
                non_ascii_chars_set.add(char)
                char_positions.append(i)
                if first_position == -1:
                    first_position = i

        has_non_ascii = len(non_ascii_chars_set) > 0
        # Preserve order of first appearance
        non_ascii_chars = ''.join(dict.fromkeys(
            char for char in text if char in non_ascii_chars_set
        ))

        return DetectionInfo(
            has_non_ascii=has_non_ascii,
            non_ascii_chars=non_ascii_chars,
            first_position=first_position,
            total_count=len(char_positions),
            char_positions=char_positions
        )

    def extract_non_ascii_chars(self, text: str) -> str:
        """Extract all non-ASCII characters (deduplicated).

        Args:
            text: Text to extract from

        Returns:
            String of non-ASCII characters (deduplicated, order preserved)
        """
        if not text:
            return ''

        seen = set()
        non_ascii = []

        for char in text:
            if not self.is_ascii_printable(char) and char not in seen:
                non_ascii.append(char)
                seen.add(char)

        return ''.join(non_ascii)
