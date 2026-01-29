"""Character utility functions.

This module provides utility functions for character processing.
"""

import unicodedata
from typing import Dict, List


def get_char_info(char: str) -> Dict[str, any]:
    """Get detailed information about a character.

    Args:
        char: Single character

    Returns:
        Dictionary containing character encoding, Unicode name, etc.
    """
    return {
        'char': char,
        'ord': ord(char),
        'hex': hex(ord(char)),
        'unicode_name': unicodedata.name(char, 'UNKNOWN'),
        'category': unicodedata.category(char)
    }


def is_printable_ascii(char: str, ascii_range: tuple = (32, 127)) -> bool:
    """Check if character is printable ASCII.

    Args:
        char: Single character
        ascii_range: ASCII range tuple (min, max)

    Returns:
        True if character is printable ASCII
    """
    if not char:
        return True
    return ascii_range[0] <= ord(char) <= ascii_range[1]


def extract_non_ascii_chars(text: str, ascii_range: tuple = (32, 127)) -> str:
    """Extract all non-ASCII characters from text (deduplicated).

    Args:
        text: Text string
        ascii_range: ASCII range

    Returns:
        String of non-ASCII characters
    """
    non_ascii = []
    seen = set()
    for char in text:
        if not is_printable_ascii(char, ascii_range) and char not in seen:
            non_ascii.append(char)
            seen.add(char)
    return ''.join(non_ascii)


def get_char_positions(text: str, target_chars: str) -> List[int]:
    """Get all positions of target characters in text.

    Args:
        text: Text string
        target_chars: Target character set

    Returns:
        List of positions
    """
    positions = []
    for i, char in enumerate(text):
        if char in target_chars:
            positions.append(i)
    return positions
