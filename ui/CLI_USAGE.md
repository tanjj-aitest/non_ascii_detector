# CLI Interface Usage Guide

## Overview

The CLI (Command Line Interface) provides an interactive, user-friendly way to use the Non-ASCII Character Detector. It guides users through the configuration process with prompts and validation.

## Features

- ✅ **Interactive prompts** - Step-by-step guidance for all parameters
- ✅ **Input validation** - Checks directory existence and validity
- ✅ **Flexible file type selection** - Choose which file types to scan
- ✅ **Configuration confirmation** - Review settings before starting
- ✅ **Real-time progress** - See detection progress and results
- ✅ **Error handling** - Graceful handling of interruptions and errors

## How to Run

### Method 1: Direct Execution
```bash
# Navigate to the ui directory
cd non_ascii_detector/ui

# Run the CLI interface
python cli_interface.py
```

### Method 2: As a Module
```bash
# From the project root
cd non_ascii_detector

# Run as a module
python -m ui.cli_interface
```

### Method 3: From Anywhere
```bash
# Add the path and run
python d:/DIP/DevRelated/Python_detect\ non-ascii\ characters\ in\ esub\ package/non_ascii_detector/ui/cli_interface.py
```

## Interactive Workflow

### Step 1: Welcome Screen
```
======================================================================
  Non-ASCII Character Detector
======================================================================
  For detecting non-ASCII characters in e-sub packages
======================================================================
```

### Step 2: Enter Scan Directory
```
Enter directory path to scan: d:/esub/package
```

**Tips:**
- You can paste the full path
- Quotes are automatically removed
- Path validation is performed
- If directory doesn't exist, you can retry or cancel

### Step 3: Enter Output Directory (Optional)
```
Output path (default: d:/esub/package)
Enter output directory path (press Enter for default):
```

**Tips:**
- Press Enter to use the scan directory as output
- Or specify a different output location

### Step 4: Select File Types
```
Supported file types:
  1. All (xpt, xml, txt, xsl)
  2. XPT files only
  3. Text files only (xml, txt, xsl)
  4. Custom

Please select (1-4, default 1):
```

**Options:**
- **1** - Scan all supported file types (default)
- **2** - Only scan XPT (SAS transport) files
- **3** - Only scan text files (XML, TXT, XSL)
- **4** - Custom selection (you'll be prompted to enter extensions)

**Custom Example:**
```
Please select (1-4, default 1): 4
Enter file extensions, comma-separated (e.g., xpt,xml): xpt,txt
```

### Step 5: Confirm Settings
```
----------------------------------------------------------------------
Detection Configuration:
  Scan directory: ./data/esub_package
  Output directory: ./data/esub_package
  File types: All supported types
----------------------------------------------------------------------

Confirm and start detection? (Y/n):
```

**Tips:**
- Review all settings carefully
- Press Enter or type 'Y' to proceed
- Type 'n' to cancel

### Step 6: Detection Progress
```
Starting detection...

2026-01-22 14:42:00 - __main__ - INFO - Starting detection in: d:/esub/package
2026-01-22 14:42:00 - __main__ - INFO - Scanning directory...
2026-01-22 14:42:01 - __main__ - INFO - Found 15 files to process
2026-01-22 14:42:01 - __main__ - INFO - Detecting non-ASCII characters...
2026-01-22 14:42:01 - __main__ - INFO - Processing [1/15]: adsl.xpt
2026-01-22 14:42:02 - __main__ - INFO -   Found 3 non-ASCII issues
...
```

### Step 7: Results Summary
```
============================================================
DETECTION SUMMARY
============================================================
Total files scanned: 15
Files with non-ASCII characters: 3
Total non-ASCII issues found: 8
============================================================

======================================================================
Detection Complete!
======================================================================

Found 3 files with non-ASCII characters:
  - adsl.xpt: 3 issues
  - define.xml: 2 issues
  - readme.txt: 3 issues

Detailed report saved to: d:/esub/package/ESUB_dbchars.xlsx
======================================================================
```

## Example Sessions

### Example 1: Scan All Files
```
Enter directory path to scan: d:/esub/package
Output path (default: d:/esub/package)
Enter output directory path (press Enter for default): [Enter]

Supported file types:
  1. All (xpt, xml, txt, xsl)
  2. XPT files only
  3. Text files only (xml, txt, xsl)
  4. Custom
Please select (1-4, default 1): [Enter]

Confirm and start detection? (Y/n): Y
```

### Example 2: Scan Only XPT Files
```
Enter directory path to scan: d:/esub/package
Output path (default: d:/esub/package)
Enter output directory path (press Enter for default): [Enter]

Supported file types:
  1. All (xpt, xml, txt, xsl)
  2. XPT files only
  3. Text files only (xml, txt, xsl)
  4. Custom
Please select (1-4, default 1): 2

Confirm and start detection? (Y/n): Y
```

### Example 3: Custom Output Directory
```
Enter directory path to scan: d:/esub/package
Output path (default: d:/esub/package)
Enter output directory path (press Enter for default): d:/output/reports

Supported file types:
  1. All (xpt, xml, txt, xsl)
  2. XPT files only
  3. Text files only (xml, txt, xsl)
  4. Custom
Please select (1-4, default 1): [Enter]

Confirm and start detection? (Y/n): Y
```

## Error Handling

### Directory Not Found
```
Enter directory path to scan: d:/nonexistent
Error: Directory does not exist: d:/nonexistent
Try again? (Y/n): Y
Enter directory path to scan: d:/esub/package
```

### User Cancellation
```
Enter directory path to scan: d:/nonexistent
Error: Directory does not exist: d:/nonexistent
Try again? (Y/n): n
User cancelled operation
```

### Keyboard Interrupt (Ctrl+C)
```
Enter directory path to scan: ^C

Program exited
```

### Detection Interrupted
```
Starting detection...
...
^C

Warning: Detection interrupted by user
```

## Tips and Best Practices

### 1. Path Input
- **Relative paths**: Recommended for portability
  - ✅ `./data/esub_package`
  - ✅ `../esub_package`
  - ✅ `data/esub_package`

- **Absolute paths**: Use forward slashes `/` or double backslashes `\\`
  - ✅ `/home/user/esub/package` (Linux/Mac)
  - ✅ `C:/Users/user/esub/package` (Windows)
  - ✅ `C:\\Users\\user\\esub\\package` (Windows)
  - ❌ `C:\Users\user\esub\package` (single backslash may cause issues)

- **Quotes**: Automatically removed, so both work:
  - `"./data/esub_package"`
  - `./data/esub_package`

### 2. File Type Selection
- **Default (Option 1)**: Best for comprehensive scanning
- **XPT only (Option 2)**: Faster if you only need to check SAS datasets
- **Text only (Option 3)**: For XML, TXT, XSL files
- **Custom (Option 4)**: Maximum flexibility

### 3. Output Location
- **Same as scan directory**: Convenient for single-use scans
- **Separate output directory**: Better for repeated scans or archiving

### 4. Interruption
- Press `Ctrl+C` to cancel at any time
- Detection can be safely interrupted
- Partial results may not be saved

## Comparison with Command-Line Arguments

### CLI Interface (Interactive)
```bash
python ui/cli_interface.py
# Then follow prompts
```

**Pros:**
- User-friendly, guided process
- Input validation and error messages
- No need to remember command syntax
- Great for occasional use

**Cons:**
- Not suitable for automation
- Requires manual input

### Main Program (Command-Line)
```bash
python main.py "d:/esub/package" --output "d:/output"
```

**Pros:**
- Scriptable and automatable
- Faster for repeated tasks
- Can be integrated into workflows

**Cons:**
- Need to remember command syntax
- Less guidance for errors

## Troubleshooting

### Issue: "Error: Path cannot be empty"
**Solution**: Make sure to enter a directory path when prompted.

### Issue: "Error: Directory does not exist"
**Solution**:
- Check the path is correct
- Ensure the directory exists
- Use absolute paths for clarity

### Issue: "Error: Not a valid directory"
**Solution**: The path points to a file, not a directory. Enter a directory path.

### Issue: "EOFError: EOF when reading a line"
**Solution**: This occurs when running in non-interactive mode (e.g., automated scripts). Use the main program with command-line arguments instead:
```bash
python main.py "d:/esub/package"
```

### Issue: Detection seems stuck
**Solution**:
- Large files may take time to process
- Check the log output for progress
- Press `Ctrl+C` to interrupt if needed

## Advanced Usage

### Running with Custom Configuration
While the CLI interface uses default configuration, you can modify the config file before running:

1. Edit `non_ascii_detector/config.yaml`
2. Run the CLI interface
3. Your custom settings will be used

### Logging
- Log file: `non_ascii_detector.log` (in current directory)
- Log level: INFO (default)
- Both file and console output

## Related Documentation

- [`../README.md`](../README.md) - Project overview
- [`../QUICKSTART.md`](../QUICKSTART.md) - Quick start guide
- [`../main.md`](../main.md) - Main program documentation
- [`../config/config.md`](../config/config.md) - Configuration guide

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the main documentation
3. Check the log file for detailed error messages
4. Ensure all dependencies are installed: `pip install -r requirements.txt`
