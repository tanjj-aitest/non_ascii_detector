"""File utility functions.

This module provides utility functions for file processing.
"""

from pathlib import Path


def get_file_size_mb(filepath: str) -> float:
    """Get file size in MB.

    Args:
        filepath: File path

    Returns:
        File size in MB
    """
    return Path(filepath).stat().st_size / (1024 * 1024)


def is_file_too_large(filepath: str, max_size_mb: int = 100) -> bool:
    """Check if file is too large.

    Args:
        filepath: File path
        max_size_mb: Maximum size in MB

    Returns:
        True if file is too large
    """
    return get_file_size_mb(filepath) > max_size_mb


def ensure_directory_exists(dirpath: str):
    """Ensure directory exists, create if not.

    Args:
        dirpath: Directory path
    """
    Path(dirpath).mkdir(parents=True, exist_ok=True)


def get_safe_filename(filename: str, max_length: int = 255) -> str:
    """Get safe filename (remove invalid characters).

    Args:
        filename: Original filename
        max_length: Maximum length

    Returns:
        Safe filename
    """
    invalid_chars = '<>:"/\\|?*'
    safe_name = filename
    for char in invalid_chars:
        safe_name = safe_name.replace(char, '_')
    return safe_name[:max_length]
