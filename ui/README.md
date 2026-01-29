# User Interface Module

This module provides user-friendly interfaces for the Non-ASCII Character Detector.

## Available Interfaces

### 1. CLI Interface (Command Line Interactive)

**File**: [`cli_interface.py`](cli_interface.py)

An interactive command-line interface that guides users through the detection process with prompts and validation.

**Features**:
- ✅ Step-by-step interactive prompts
- ✅ Input validation and error handling
- ✅ Flexible file type selection
- ✅ Configuration confirmation
- ✅ Real-time progress display
- ✅ User-friendly error messages

**Usage**:
```bash
# Run the interactive CLI
python ui/cli_interface.py

# Or as a module
python -m ui.cli_interface
```

**Documentation**: See [`CLI_USAGE.md`](CLI_USAGE.md) for detailed usage guide.

**Best for**:
- Users who prefer guided, interactive workflows
- Occasional or one-time scans
- Users unfamiliar with command-line arguments
- Situations requiring input validation

### 2. Demo Script

**File**: [`demo_cli.py`](demo_cli.py)

A demonstration script that shows how the CLI interface works.

**Usage**:
```bash
python ui/demo_cli.py
```

**Options**:
1. Show CLI features
2. Run interactive demo
3. Exit

## Comparison: CLI vs Command-Line

| Feature | CLI Interface | Command-Line (main.py) |
|---------|--------------|------------------------|
| **Ease of Use** | ⭐⭐⭐⭐⭐ Very easy | ⭐⭐⭐ Moderate |
| **Speed** | ⭐⭐⭐ Interactive | ⭐⭐⭐⭐⭐ Fast |
| **Automation** | ❌ Not suitable | ✅ Fully scriptable |
| **Validation** | ✅ Built-in | ⚠️ Manual |
| **Guidance** | ✅ Step-by-step | ⚠️ Help text only |
| **Flexibility** | ⭐⭐⭐⭐ High | ⭐⭐⭐⭐⭐ Very high |

## Quick Start Examples

### Example 1: Using CLI Interface
```bash
cd non_ascii_detector/ui
python cli_interface.py

# Follow the prompts:
# 1. Enter scan directory: d:/esub/package
# 2. Enter output directory: [Enter for default]
# 3. Select file types: 1 [for all types]
# 4. Confirm: Y
```

### Example 2: Using Command-Line
```bash
cd non_ascii_detector
python main.py "d:/esub/package"

# With options:
python main.py "d:/esub/package" --output "d:/output" --log-level DEBUG
```

## Module Structure

```
ui/
├── __init__.py              # Module initialization
├── cli_interface.py         # Interactive CLI interface
├── demo_cli.py              # Demo script
├── CLI_USAGE.md             # Detailed CLI usage guide
└── README.md                # This file
```

## CLI Interface Workflow

```
┌─────────────────────────────────────┐
│     Welcome Screen                  │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Step 1: Enter Scan Directory       │
│  - Input validation                 │
│  - Path existence check             │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Step 2: Enter Output Directory     │
│  - Optional (defaults to scan dir)  │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Step 3: Select File Types          │
│  - All types                        │
│  - XPT only                         │
│  - Text only                        │
│  - Custom                           │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Step 4: Confirm Configuration      │
│  - Review all settings              │
│  - Confirm or cancel                │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Step 5: Execute Detection          │
│  - Real-time progress               │
│  - Logging output                   │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Step 6: Display Results            │
│  - Summary statistics               │
│  - Output file location             │
└─────────────────────────────────────┘
```

## Class Reference

### CLIInterface

**Location**: [`cli_interface.py`](cli_interface.py)

Main class for the interactive command-line interface.

#### Methods

##### `__init__()`
Initialize the CLI interface with default configuration.

##### `run()`
Run the interactive interface workflow.

##### `_print_welcome()`
Display welcome message and program information.

##### `_get_root_path() -> str`
Prompt user for scan directory with validation.

**Returns**: Valid directory path

**Features**:
- Path validation
- Existence checking
- Quote removal
- Retry option

##### `_get_output_path(default_path: str) -> str`
Prompt user for output directory.

**Args**:
- `default_path`: Default output path

**Returns**: Output directory path

##### `_get_file_types() -> Optional[list]`
Prompt user to select file types to scan.

**Returns**: List of file extensions, or None for all types

**Options**:
1. All supported types
2. XPT files only
3. Text files only
4. Custom selection

##### `_confirm_settings(root_path, output_path, file_types) -> bool`
Display configuration and ask for confirmation.

**Returns**: True if confirmed, False if cancelled

##### `_run_detection(root_path, output_path, file_types)`
Execute the detection process.

**Features**:
- Configuration update
- Detector initialization
- Progress logging
- Error handling

##### `_display_results(results, output_path)`
Display detection results summary.

**Shows**:
- Number of files with issues
- Sample of problematic files
- Output file location

## Error Handling

The CLI interface handles various error scenarios:

### Input Errors
- Empty path input
- Non-existent directory
- Invalid directory path
- Invalid file type selection

### Runtime Errors
- Keyboard interrupt (Ctrl+C)
- Detection errors
- Export errors
- Permission errors

### Error Messages
All error messages are user-friendly and provide guidance:
```
❌ Error: Directory does not exist: d:/nonexistent
Try again? (Y/n):
```

## Tips for Users

### 1. Path Input
- Use relative paths: `./data/esub_package`
- Or absolute paths with forward slashes: `/home/user/esub/package` (Linux/Mac), `C:/Users/user/esub/package` (Windows)
- Or double backslashes: `C:\\Users\\user\\esub\\package` (Windows)
- Quotes are automatically removed
- Relative paths are supported

### 2. Interruption
- Press `Ctrl+C` to cancel at any time
- Safe to interrupt during detection
- Partial results may not be saved

### 3. File Type Selection
- **All types**: Most comprehensive
- **XPT only**: Faster for SAS datasets
- **Text only**: For documentation files
- **Custom**: Maximum flexibility

### 4. Output Location
- Same directory: Convenient for single scans
- Separate directory: Better for archiving

## Integration with Main Program

The CLI interface uses the same core components as the main program:

```python
from config import Config
from main import NonASCIIDetector

# CLI creates and configures these
config = Config()
detector = NonASCIIDetector(config)
results = detector.run(root_path, export_excel=True, output_path=output_path)
```

## Future Enhancements

Potential future additions to the UI module:

- [ ] **GUI Interface** - Graphical user interface using tkinter
- [ ] **Web Interface** - Browser-based interface using Streamlit or Gradio
- [ ] **Progress Bar** - Visual progress indicator
- [ ] **Configuration Wizard** - Advanced configuration options
- [ ] **Batch Mode** - Process multiple directories
- [ ] **Report Viewer** - Built-in Excel report viewer

## Related Documentation

- [`../README.md`](../README.md) - Project overview
- [`../QUICKSTART.md`](../QUICKSTART.md) - Quick start guide
- [`../main.md`](../main.md) - Main program documentation
- [`CLI_USAGE.md`](CLI_USAGE.md) - Detailed CLI usage guide

## Support

For issues or questions about the UI module:

1. Check [`CLI_USAGE.md`](CLI_USAGE.md) for detailed usage instructions
2. Review error messages carefully
3. Check the log file: `non_ascii_detector.log`
4. Ensure dependencies are installed: `pip install -r requirements.txt`

## License

This module is part of the Non-ASCII Character Detector project.
