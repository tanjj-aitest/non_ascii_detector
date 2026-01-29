"""Configuration management module for non-ASCII character detector.

This module provides the Config class for managing all runtime configuration parameters.
"""

from dataclasses import dataclass, field, asdict
from typing import Dict, List, Tuple
from pathlib import Path
import yaml
import json


class ConfigFileNotFoundError(Exception):
    """Raised when configuration file is not found."""
    pass


class ConfigValidationError(Exception):
    """Raised when configuration validation fails."""
    pass


class ConfigParseError(Exception):
    """Raised when configuration file parsing fails."""
    pass


@dataclass
class Config:
    """Configuration class - manages all runtime configuration parameters."""

    # ASCII character range configuration
    ascii_printable_range: Tuple[int, int] = (32, 127)

    # Supported file types mapping
    supported_file_types: Dict[str, str] = field(default_factory=lambda: {
        'xpt': 'XPTDetector',
        'xml': 'TextDetector',
        'txt': 'TextDetector',
        'xsl': 'TextDetector'
    })

    # Output configuration
    output_filename: str = 'ESUB_dbchars.xlsx'

    # Encoding configuration
    default_encoding: str = 'utf-8'
    fallback_encodings: List[str] = field(default_factory=lambda: [
        'latin-1', 'cp1252', 'iso-8859-1', 'gbk', 'gb2312'
    ])

    # File processing limits
    max_file_size: int = 100 * 1024 * 1024  # 100MB
    max_string_length: int = 20000

    # Exclude patterns
    exclude_patterns: List[str] = field(default_factory=lambda: [
        '*ESUB_dbchars.xlsx',
        '*.log',
        '*.tmp'
    ])

    # Parallel processing configuration
    max_workers: int = 4
    enable_parallel: bool = True

    # Logging configuration
    log_level: str = 'INFO'
    log_file: str = 'non_ascii_detector.log'

    @classmethod
    def from_file(cls, filepath: str) -> 'Config':
        """Load configuration from file.

        Args:
            filepath: Path to configuration file (YAML or JSON)

        Returns:
            Config object with loaded parameters

        Raises:
            ConfigFileNotFoundError: If file doesn't exist
            ConfigParseError: If file cannot be parsed
        """
        file_path = Path(filepath)

        if not file_path.exists():
            raise ConfigFileNotFoundError(f"Configuration file not found: {filepath}")

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                if file_path.suffix.lower() in ['.yaml', '.yml']:
                    data = yaml.safe_load(f)
                elif file_path.suffix.lower() == '.json':
                    data = json.load(f)
                else:
                    raise ConfigParseError(f"Unsupported file format: {file_path.suffix}")

            # Create config with loaded data
            config = cls()

            # Update fields from loaded data
            for key, value in data.items():
                if hasattr(config, key):
                    # Convert list to tuple for ascii_printable_range
                    if key == 'ascii_printable_range' and isinstance(value, list):
                        value = tuple(value)
                    setattr(config, key, value)

            # Validate the configuration
            config.validate()

            return config

        except (yaml.YAMLError, json.JSONDecodeError) as e:
            raise ConfigParseError(f"Failed to parse configuration file: {e}")

    def to_dict(self) -> dict:
        """Convert configuration to dictionary.

        Returns:
            Dictionary representation of configuration
        """
        return asdict(self)

    def validate(self) -> bool:
        """Validate configuration parameters.

        Returns:
            True if configuration is valid

        Raises:
            ConfigValidationError: If validation fails
        """
        # Validate ASCII range
        if not isinstance(self.ascii_printable_range, tuple) or len(self.ascii_printable_range) != 2:
            raise ConfigValidationError("ascii_printable_range must be a tuple of 2 integers")

        if self.ascii_printable_range[0] >= self.ascii_printable_range[1]:
            raise ConfigValidationError("Invalid ASCII range: min must be less than max")

        # Validate file size limit
        if self.max_file_size <= 0:
            raise ConfigValidationError("max_file_size must be positive")

        # Validate max workers
        if self.max_workers <= 0:
            raise ConfigValidationError("max_workers must be positive")

        # Validate log level
        valid_log_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        if self.log_level.upper() not in valid_log_levels:
            raise ConfigValidationError(f"log_level must be one of {valid_log_levels}")

        return True

    def save_to_file(self, filepath: str, format: str = 'yaml'):
        """Save configuration to file.

        Args:
            filepath: Path to save configuration
            format: File format ('yaml' or 'json')
        """
        data = self.to_dict()

        with open(filepath, 'w', encoding='utf-8') as f:
            if format.lower() == 'yaml':
                yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
            elif format.lower() == 'json':
                json.dump(data, f, indent=2, ensure_ascii=False)
            else:
                raise ValueError(f"Unsupported format: {format}")
