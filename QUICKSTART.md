# Quick Start Guide

## Installation

1. **Install Python dependencies:**
   ```bash
   cd non_ascii_detector
   pip install -r requirements.txt
   ```

2. **Verify installation:**
   ```bash
   python -c "import pandas, openpyxl, pyreadstat, yaml; print('All dependencies installed successfully!')"
   ```

## Usage Examples

### Example 1: Interactive Mode (Recommended for beginners)

```bash
python ui/cli_interface.py
```

Then follow the prompts:
- Enter the path to your e-sub package directory
- Choose output directory (or press Enter for default)
- Select file types to scan
- Confirm and start

### Example 2: Command Line Mode

```bash
# Scan a directory
python main.py "./data/Sample eSub Package"

# Scan with custom output location
python main.py "./data/esub_package" --output "./results"

# Scan with custom configuration
python main.py "./data/esub_package" --config config.yaml

# Enable debug logging
python main.py "./data/esub_package" --log-level DEBUG
```

### Example 3: Python Script

Create a file `run_detection.py`:

```python
import sys
import os

# Add the non_ascii_detector directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config
from main import NonASCIIDetector

# Configure
config = Config()
config.log_level = 'INFO'

# Create detector
detector = NonASCIIDetector(config)

# Run detection
results = detector.run(
    root_path="./data/esub_package",
    export_excel=True,
    output_path="./results"
)

# Print summary
print(f"\nDetection complete!")
print(f"Files with issues: {len(results)}")
for filename, issues in results.items():
    print(f"  - {filename}: {len(issues)} issues")
```

Run it:
```bash
python run_detection.py
```

## Understanding the Output

The tool creates an Excel file `ESUB_dbchars.xlsx` with:

### FilePath Sheet
- Lists all scanned files
- Files with non-ASCII characters are highlighted as hyperlinks
- Click the filename to jump to detailed results

### Detail Sheets (one per file with issues)
Each sheet contains:
- **File Path**: Full path to the file
- **Error Level**: Type of issue (DSLABEL, VARLABEL, VARVALUE, FILESTR)
- **Value**: The text containing non-ASCII characters
- **If non-ASCII?**: Always "True" in these sheets
- **Specific Non-ASCII characters**: The actual non-ASCII characters found
- **1st position**: Position of first non-ASCII character
- **Line Number**: For text files, which line
- **Variable Name**: For XPT files, which variable
- **Row Number**: For XPT data values, which row

## Common Scenarios

### Scenario 1: Scan only XPT files

```bash
python main.py "./data/esub_package"
```

Then when prompted, select option 2 (XPT files only).

Or use Python:
```python
config = Config()
config.supported_file_types = {'xpt': 'XPTDetector'}
detector = NonASCIIDetector(config)
detector.run("./data/esub_package")
```

### Scenario 2: Scan only text files

```bash
python main.py "./data/esub_package"
```

Select option 3 (Text files only).

### Scenario 3: Custom file types

Edit `config.yaml`:
```yaml
supported_file_types:
  xpt: XPTDetector
  xml: TextDetector
  txt: TextDetector
  xsl: TextDetector
  log: TextDetector  # Add .log files
```

Then run:
```bash
python main.py "./data/esub_package" --config config.yaml
```

## Troubleshooting

### Issue: "pyreadstat not found"

**Solution:**
```bash
pip install pyreadstat
```

If that fails on Windows:
```bash
pip install pyreadstat --only-binary :all:
```

### Issue: "Permission denied" when writing Excel

**Solution:**
- Close the Excel file if it's open
- Check you have write permissions to the output directory
- Try a different output directory:
  ```bash
  python main.py "./data/esub_package" --output "./temp"
  ```

### Issue: "Memory error" with large files

**Solution:**
Edit `config.yaml`:
```yaml
max_file_size: 52428800  # Reduce to 50MB
```

### Issue: Encoding errors

**Solution:**
The tool tries multiple encodings automatically. To add more, edit `config.yaml`:
```yaml
fallback_encodings:
  - latin-1
  - cp1252
  - iso-8859-1
  - gbk
  - gb2312
  - shift-jis  # Add for Japanese
  - euc-kr     # Add for Korean
```

## Tips

1. **Large directories**: The tool processes files sequentially. For very large directories, consider:
   - Scanning subdirectories separately
   - Using the `--log-level DEBUG` option to monitor progress

2. **Repeated scans**: The tool overwrites the output Excel file. To keep previous results:
   ```bash
   python main.py "./data/esub_package" --output "./results/scan1"
   python main.py "./data/esub_package" --output "./results/scan2"
   ```

3. **Automation**: Create a batch file (Windows) or shell script (Linux/Mac):

   **Windows (scan.bat):**
   ```batch
   @echo off
   python main.py "./data/esub_package" --output "./results"
   pause
   ```

   **Linux/Mac (scan.sh):**
   ```bash
   #!/bin/bash
   python main.py "/path/to/esub/package" --output "/path/to/results"
   ```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Customize [config.yaml](config.yaml) for your needs
- Check the log file `non_ascii_detector.log` for detailed execution information
