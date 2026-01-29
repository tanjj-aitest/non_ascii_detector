"""File scanner module.

This module provides functionality to recursively scan directories and identify files to process.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional
import fnmatch


class DirectoryNotFoundError(Exception):
    """Raised when directory is not found."""
    pass


@dataclass
class FileInfo:
    """File information data class."""
    filepath: str          # Complete file path
    filedir: str           # File directory
    filename: str          # File name (with extension)
    fileext: str           # File extension (lowercase, without dot)
    filesize: int          # File size (bytes)

    @classmethod
    def from_path(cls, filepath: Path) -> 'FileInfo':
        """Create FileInfo from Path object.

        Args:
            filepath: Path object

        Returns:
            FileInfo instance
        """
        return cls(
            filepath=str(filepath),
            filedir=str(filepath.parent),
            filename=filepath.name,
            fileext=filepath.suffix.lstrip('.').lower(),
            filesize=filepath.stat().st_size
        )


class FileScanner:
    """File scanner - scans directories and identifies files to process."""

    def __init__(self, config):
        """Initialize file scanner.

        Args:
            config: Configuration object
        """
        self.config = config

    def scan_directory(
        self,
        root_path: str,
        file_types: Optional[List[str]] = None,
        exclude_patterns: Optional[List[str]] = None,
        recursive: bool = True
    ) -> List[FileInfo]:
        """Scan directory and return file list.

        Args:
            root_path: Root directory path
            file_types: List of file extensions to scan, None for all supported types
            exclude_patterns: List of file patterns to exclude
            recursive: Whether to scan recursively

        Returns:
            List of FileInfo objects

        Raises:
            DirectoryNotFoundError: If directory doesn't exist
            PermissionError: If no permission to access directory
        """
        root = Path(root_path)

        if not root.exists():
            raise DirectoryNotFoundError(f"Directory not found: {root_path}")

        if not root.is_dir():
            raise DirectoryNotFoundError(f"Not a directory: {root_path}")

        # Use default file types if not specified
        if file_types is None:
            file_types = list(self.config.supported_file_types.keys())

        # Use default exclude patterns if not specified
        if exclude_patterns is None:
            exclude_patterns = self.config.exclude_patterns

        file_list = []

        try:
            # Use rglob for recursive, glob for non-recursive
            pattern = '**/*' if recursive else '*'

            for filepath in root.glob(pattern):
                if filepath.is_file():
                    if self._should_process_file(filepath, file_types, exclude_patterns):
                        try:
                            file_info = FileInfo.from_path(filepath)
                            file_list.append(file_info)
                        except (OSError, PermissionError) as e:
                            # Skip files that can't be accessed
                            continue

        except PermissionError as e:
            raise PermissionError(f"No permission to access directory: {root_path}")

        return file_list

    def _should_process_file(
        self,
        filepath: Path,
        file_types: List[str],
        exclude_patterns: List[str]
    ) -> bool:
        """Check if file should be processed.

        Args:
            filepath: Path object
            file_types: List of file extensions to include
            exclude_patterns: List of patterns to exclude

        Returns:
            True if file should be processed, False otherwise
        """
        # Check if file matches exclude patterns
        if self._match_exclude_pattern(filepath.name, exclude_patterns):
            return False

        # Check if file extension matches
        file_ext = filepath.suffix.lstrip('.').lower()
        return file_ext in file_types

    def _match_exclude_pattern(self, filename: str, patterns: List[str]) -> bool:
        """Check if filename matches any exclude pattern.

        Args:
            filename: File name to check
            patterns: List of patterns (supports wildcards)

        Returns:
            True if filename matches any pattern, False otherwise
        """
        for pattern in patterns:
            if fnmatch.fnmatch(filename, pattern):
                return True
        return False
