# Non-ASCII Character Detector

A Python tool for detecting non-ASCII characters in e-sub (electronic submission) package files. It is developed by Jianjun TAN and assisted by DIP-AI. It was initiliated by SAS program which can be found in .\ref\_detect_NON-ASCII_chars_esub.sas.
The .bat files are developed by AI for packing the python script and dependencies into a standalone executable file. The user need to install pyinstaller and python dependencies before using the .bat files.

## Features

- 🔍 **Comprehensive Detection**: Scans XPT files (SAS datasets) and text files (XML, TXT, XSL)
- 📊 **Excel Reports**: Generates detailed Excel reports with hyperlink navigation
- 🎯 **Multi-level Detection**:
  - Dataset labels (DSLABEL)
  - Variable labels (VARLABEL)
  - Variable values (VARVALUE)
  - Text file content (FILESTR)
- 🌐 **Cross-platform**: Works on Windows, Linux, and macOS
- ⚙️ **Configurable**: Supports YAML/JSON configuration files
- 🖥️ **User-friendly**: Both command-line and interactive CLI interfaces

## Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Install from source

```bash
# Clone or download the repository
cd non_ascii_detector

# Install dependencies
pip install -r requirements.txt

# Or install in development mode
pip install -e .
```

### Install dependencies only

```bash
pip install pandas openpyxl pyreadstat PyYAML
```

## Quick Start

### Method 1: Interactive CLI

```bash
python ui/cli_interface.py
```

Follow the prompts to:
1. Enter the directory path to scan
2. Choose output directory
3. Select file types to scan
4. Confirm and start detection

### Method 2: Command Line

```bash
# Basic usage
python main.py "./data/esub_package"

# Specify output directory
python main.py "./data/esub_package" --output "./output"

# Use custom configuration
python main.py "./data/esub_package" --config config.yaml

# Don't export to Excel
python main.py "./data/esub_package" --no-export

# Set log level
python main.py "./data/esub_package" --log-level DEBUG
```

### Method 3: Python API

```python
from config import Config
from main import NonASCIIDetector

# Create detector with default config
detector = NonASCIIDetector()

# Run detection
results = detector.run(
    root_path="./data/esub_package",
    export_excel=True,
    output_path="./output"
)

# Process results
for filename, issues in results.items():
    print(f"{filename}: {len(issues)} issues found")
```

## Configuration

Create a `config.yaml` file to customize behavior:

```yaml
# ASCII character range
ascii_printable_range: [32, 127]

# Supported file types
supported_file_types:
  xpt: XPTDetector
  xml: TextDetector
  txt: TextDetector
  xsl: TextDetector

# Output settings
output_filename: ESUB_dbchars.xlsx

# Encoding settings
default_encoding: utf-8
fallback_encodings:
  - latin-1
  - cp1252
  - gbk

# File processing limits
max_file_size: 104857600  # 100MB
max_string_length: 20000

# Exclude patterns
exclude_patterns:
  - '*ESUB_dbchars.xlsx'
  - '*.log'
  - '*.tmp'

# Parallel processing
max_workers: 4
enable_parallel: true

# Logging
log_level: INFO
log_file: non_ascii_detector.log
```

## Output

The tool generates an Excel file (`ESUB_dbchars.xlsx`) with:

1. **FilePath Sheet**: Overview of all scanned files
   - Files with issues are shown as hyperlinks
   - Click to jump to detailed results

2. **Detail Sheets**: One sheet per file with issues
   - File path and directory
   - Error level (DSLABEL/VARLABEL/VARVALUE/FILESTR)
   - Original value containing non-ASCII
   - Specific non-ASCII characters found
   - Position of first occurrence
   - Additional context (line number, variable name, etc.)

## Project Structure

```
non_ascii_detector/
├── config/              # Configuration management
├── core/                # Core detection logic
├── detectors/           # File type-specific detectors
├── exporters/           # Export functionality
├── ui/                  # User interfaces
├── utils/               # Utility functions
├── tests/               # Test files
├── main.py              # Main program entry
├── requirements.txt     # Dependencies
├── setup.py             # Installation configuration
└── README.md            # This file
```

## Supported File Types

- **XPT Files**: SAS transport format datasets
  - Dataset labels
  - Variable labels
  - Character variable values

- **Text Files**: XML, TXT, XSL
  - Line-by-line content scanning

## Requirements

- pandas >= 1.5.0
- openpyxl >= 3.0.0
- pyreadstat >= 1.2.0
- PyYAML >= 6.0

Optional:
- xport >= 3.0.0 (alternative XPT reader)
- chardet >= 5.0.0 (encoding detection)

## Troubleshooting

### pyreadstat installation issues

If you encounter issues installing pyreadstat on Windows:

```bash
# Try installing pre-built wheel
pip install pyreadstat --only-binary :all:

# Or use conda
conda install -c conda-forge pyreadstat
```

### Memory issues with large files

Adjust the `max_file_size` setting in configuration:

```yaml
max_file_size: 52428800  # 50MB instead of 100MB
```

### Encoding errors

The tool automatically tries multiple encodings. To add more:

```yaml
fallback_encodings:
  - latin-1
  - cp1252
  - iso-8859-1
  - gbk
  - gb2312
  - shift-jis  # Add Japanese encoding
```

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on the GitHub repository.

## Changelog

### Version 1.0.0 (2024)
- Initial release
- Support for XPT and text file detection
- Excel export with hyperlinks
- Interactive CLI interface
- Configurable settings
- Cross-platform compatibility
