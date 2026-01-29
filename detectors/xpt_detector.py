"""XPT file detector module.

This module provides functionality to detect non-ASCII characters in XPT (SAS transport format) files.
"""

from typing import List
from pathlib import Path
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from .base_detector import BaseDetector, DetectionResult, DetectionError

try:
    import pyreadstat
    import pandas as pd
    PYREADSTAT_AVAILABLE = True
except ImportError:
    PYREADSTAT_AVAILABLE = False


class XPTReadError(DetectionError):
    """Raised when XPT file reading fails."""
    pass


class XPTDetector(BaseDetector):
    """XPT file detector - detects non-ASCII characters in SAS transport format files."""

    def __init__(self, config):
        """Initialize XPT detector.

        Args:
            config: Configuration object

        Raises:
            ImportError: If pyreadstat is not available
        """
        super().__init__(config)

        if not PYREADSTAT_AVAILABLE:
            raise ImportError(
                "pyreadstat is required for XPT file detection. "
                "Install it with: pip install pyreadstat"
            )

    def detect(self, filepath: str) -> List[DetectionResult]:
        """Detect non-ASCII characters in XPT file.

        Detects at three levels:
        1. Dataset label (DSLABEL)
        2. Variable labels (VARLABEL)
        3. Variable values (VARVALUE)

        Args:
            filepath: XPT file path

        Returns:
            List of detection results

        Raises:
            FileNotFoundError: If file doesn't exist
            XPTReadError: If XPT file reading fails
        """
        if not Path(filepath).exists():
            raise FileNotFoundError(f"XPT file not found: {filepath}")

        results = []

        try:
            # Read XPT file
            df, meta = pyreadstat.read_xport(filepath)

            # Detect dataset label
            results.extend(self._detect_dataset_label(filepath, meta))

            # Detect variable labels
            results.extend(self._detect_variable_labels(filepath, meta))

            # Detect variable values
            results.extend(self._detect_variable_values(filepath, df, meta))

        except Exception as e:
            raise XPTReadError(f"Failed to read XPT file {filepath}: {e}")

        return results

    def _detect_dataset_label(
        self,
        filepath: str,
        meta
    ) -> List[DetectionResult]:
        """Detect dataset label.

        Args:
            filepath: File path
            meta: XPT metadata object

        Returns:
            List of detection results
        """
        results = []

        # Get dataset label (file_label for XPT files)
        dataset_label = getattr(meta, 'file_label', '') or ''

        if dataset_label:
            result = self._create_result(
                filepath=filepath,
                error_level='DSLABEL',
                value=dataset_label,
                dataset_name=Path(filepath).stem
            )
            if result:
                results.append(result)

        return results

    def _detect_variable_labels(
        self,
        filepath: str,
        meta
    ) -> List[DetectionResult]:
        """Detect all variable labels.

        Args:
            filepath: File path
            meta: XPT metadata object

        Returns:
            List of detection results
        """
        results = []

        # Get column names to labels mapping (it's a dictionary)
        column_names_to_labels = getattr(meta, 'column_names_to_labels', {}) or {}

        # Iterate through variable names and their labels
        for var_name, var_label in column_names_to_labels.items():
            if var_label:
                result = self._create_result(
                    filepath=filepath,
                    error_level='VARLABEL',
                    value=var_label,
                    variable_name=var_name,
                    dataset_name=Path(filepath).stem
                )
                if result:
                    results.append(result)

        return results

    def _detect_variable_values(
        self,
        filepath: str,
        df: pd.DataFrame,
        meta
    ) -> List[DetectionResult]:
        """Detect character variable values.

        Args:
            filepath: File path
            df: DataFrame
            meta: XPT metadata object

        Returns:
            List of detection results
        """
        results = []

        # Get character columns
        char_columns = self._get_character_columns(df, meta)

        # Check each character column
        for col_name in char_columns:
            # Iterate through rows
            for row_idx, value in enumerate(df[col_name], start=1):
                # Skip missing values
                if pd.isna(value):
                    continue

                # Convert to string
                str_value = str(value)

                # Truncate if too long
                if len(str_value) > self.config.max_string_length:
                    str_value = str_value[:self.config.max_string_length]

                result = self._create_result(
                    filepath=filepath,
                    error_level='VARVALUE',
                    value=str_value,
                    variable_name=col_name,
                    row_number=row_idx,
                    dataset_name=Path(filepath).stem
                )
                if result:
                    results.append(result)

        return results

    def _get_character_columns(
        self,
        df: pd.DataFrame,
        meta
    ) -> List[str]:
        """Get all character variable column names.

        Args:
            df: DataFrame
            meta: XPT metadata object

        Returns:
            List of character column names
        """
        char_columns = []

        # Get variable types from metadata (it's a dictionary)
        readstat_variable_types = getattr(meta, 'readstat_variable_types', {}) or {}

        for col_name in df.columns:
            # Check if column is object/string type in DataFrame
            if df[col_name].dtype == 'object':
                char_columns.append(col_name)
            # Also check metadata if available
            elif col_name in readstat_variable_types:
                var_type = readstat_variable_types[col_name]
                # pyreadstat uses 'string' for character variables
                if var_type == 'string' or 'string' in str(var_type).lower():
                    char_columns.append(col_name)

        return char_columns
