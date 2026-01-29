# CLI Interface Summary

## Overview

The [`cli_interface.py`](cli_interface.py) module provides an **interactive command-line interface** for the Non-ASCII Character Detector. It offers a user-friendly, guided workflow that makes the tool accessible to users who may not be familiar with command-line arguments.

## Key Features

### ✅ User-Friendly Design
- **Step-by-step prompts**: Clear instructions at each step
- **Input validation**: Automatic checking of paths and inputs
- **Error recovery**: Retry options when errors occur
- **Confirmation step**: Review settings before execution

### ✅ Flexible Configuration
- **File type selection**: Choose which files to scan
  - All supported types (XPT, XML, TXT, XSL)
  - XPT files only
  - Text files only
  - Custom selection
- **Output location**: Specify where to save results
- **Path handling**: Automatic quote removal and validation

### ✅ Real-Time Feedback
- **Progress logging**: See what's happening in real-time
- **Result summary**: Clear display of findings
- **Error messages**: Helpful guidance when issues occur

## Quick Comparison

| Aspect | CLI Interface | Command-Line (main.py) |
|--------|--------------|------------------------|
| **Learning Curve** | Low - guided prompts | Medium - need to know arguments |
| **Speed** | Slower - interactive | Faster - direct execution |
| **Validation** | Automatic | Manual |
| **Automation** | Not suitable | Perfect for scripts |
| **Best For** | First-time users, occasional use | Power users, automation |

## How to Use

### Basic Usage
```bash
# Navigate to the ui directory
cd non_ascii_detector/ui

# Run the CLI interface
python cli_interface.py
```

### What Happens
1. **Welcome screen** displays
2. **Prompt for scan directory** - enter the path to scan
3. **Prompt for output directory** - press Enter for default or specify
4. **File type selection** - choose what to scan
5. **Confirmation** - review and confirm settings
6. **Detection runs** - see progress in real-time
7. **Results displayed** - summary and output file location

## Example Session

```
======================================================================
  Non-ASCII Character Detector
======================================================================
  For detecting non-ASCII characters in e-sub packages
======================================================================

Enter directory path to scan: d:/esub/package
✅ Valid directory: d:/esub/package

Output path (default: d:/esub/package)
Enter output directory path (press Enter for default): [Enter]
✅ Output directory: d:/esub/package

Supported file types:
  1. All (xpt, xml, txt, xsl)
  2. XPT files only
  3. Text files only (xml, txt, xsl)
  4. Custom

Please select (1-4, default 1): 1
✅ Selected: All supported types

----------------------------------------------------------------------
Detection Configuration:
  Scan directory: ./data/esub_package
  Output directory: ./data/esub_package
  File types: All supported types
----------------------------------------------------------------------

Confirm and start detection? (Y/n): Y

Starting detection...

2026-01-22 14:42:00 - INFO - Starting detection in: ./data/esub_package
2026-01-22 14:42:00 - INFO - Scanning directory...
2026-01-22 14:42:01 - INFO - Found 15 files to process
2026-01-22 14:42:01 - INFO - Detecting non-ASCII characters...
2026-01-22 14:42:01 - INFO - Processing [1/15]: adsl.xpt
2026-01-22 14:42:02 - INFO -   Found 3 non-ASCII issues
...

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

## Code Structure

### Main Class: `CLIInterface`

```python
class CLIInterface:
    """Command line interactive interface."""

    def __init__(self):
        """Initialize with default config."""
        self.config = Config()
        self.detector = None

    def run(self):
        """Run the interactive workflow."""
        # 1. Welcome
        # 2. Get inputs
        # 3. Confirm
        # 4. Execute
        # 5. Display results
```

### Key Methods

| Method | Purpose |
|--------|---------|
| `_print_welcome()` | Display welcome message |
| `_get_root_path()` | Get and validate scan directory |
| `_get_output_path()` | Get output directory |
| `_get_file_types()` | Select file types to scan |
| `_confirm_settings()` | Review and confirm configuration |
| `_run_detection()` | Execute the detection |
| `_display_results()` | Show results summary |

## Error Handling

The CLI interface handles various scenarios gracefully:

### Input Errors
```
Enter directory path to scan: d:/nonexistent
Error: Directory does not exist: d:/nonexistent
Try again? (Y/n): Y
```

### User Cancellation
```
Confirm and start detection? (Y/n): n
Operation cancelled
```

### Keyboard Interrupt
```
Enter directory path to scan: ^C

Program exited
```

### Detection Errors
```
Starting detection...
...
Error during detection: [error details]
[Full traceback displayed]
```

## Integration

The CLI interface uses the same core components as the main program:

```python
# Configuration
from config import Config
config = Config()

# Main detector
from main import NonASCIIDetector
detector = NonASCIIDetector(config)

# Execution
results = detector.run(
    root_path=root_path,
    export_excel=True,
    output_path=output_path
)
```

## When to Use CLI Interface

### ✅ Use CLI Interface When:
- You're using the tool for the first time
- You want guided, step-by-step workflow
- You need input validation
- You're doing occasional, one-time scans
- You prefer interactive prompts over command-line arguments

### ❌ Use Command-Line Instead When:
- You need to automate the process
- You're running repeated scans
- You want maximum speed
- You're integrating into scripts or workflows
- You're comfortable with command-line arguments

## Files in This Module

| File | Purpose |
|------|---------|
| [`cli_interface.py`](cli_interface.py) | Main CLI interface implementation |
| [`CLI_USAGE.md`](CLI_USAGE.md) | Detailed usage guide with examples |
| [`demo_cli.py`](demo_cli.py) | Demonstration script |
| [`README.md`](README.md) | Module overview and documentation |
| [`CLI_INTERFACE_SUMMARY.md`](CLI_INTERFACE_SUMMARY.md) | This file |

## Related Documentation

- **Main Documentation**: [`../README.md`](../README.md)
- **Quick Start**: [`../QUICKSTART.md`](../QUICKSTART.md)
- **Detailed CLI Usage**: [`CLI_USAGE.md`](CLI_USAGE.md)
- **Main Program**: [`../main.md`](../main.md)

## Tips for Best Experience

1. **Path Input**: Use forward slashes (`/`) for cross-platform compatibility
2. **Defaults**: Press Enter to accept default values
3. **Cancellation**: Press Ctrl+C anytime to exit
4. **Review**: Always review the configuration confirmation before proceeding
5. **Logs**: Check `non_ascii_detector.log` for detailed information

## Future Enhancements

Potential improvements for the CLI interface:

- [ ] Progress bar for file processing
- [ ] Color-coded output (using colorama)
- [ ] Configuration save/load
- [ ] Recent paths history
- [ ] Batch processing mode
- [ ] Interactive result viewer

## Conclusion

The CLI interface makes the Non-ASCII Character Detector accessible and easy to use for all users, regardless of their command-line experience. It provides a safe, guided workflow with built-in validation and clear feedback at every step.

For advanced users or automation needs, the command-line interface ([`main.py`](../main.py)) remains available with full flexibility and scriptability.
