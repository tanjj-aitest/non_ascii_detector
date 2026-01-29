"""Command line interface module.

This module provides an interactive command line interface for the detector.
"""

from pathlib import Path
from typing import Optional
import sys
import os

# Add parent directory to path for imports
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    application_path = sys._MEIPASS
else:
    # Running as script
    application_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

sys.path.insert(0, application_path)

from config.config import Config
from main import NonASCIIDetector


class CLIInterface:
    """Command line interactive interface - provides friendly user interaction."""

    def __init__(self):
        """Initialize CLI interface."""
        self.config = Config()
        self.detector = None

    def run(self):
        """Run interactive interface."""
        self._print_welcome()

        # Get user input
        root_path = self._get_root_path()
        output_path = self._get_output_path(root_path)
        file_types = self._get_file_types()

        # Confirm settings
        if not self._confirm_settings(root_path, output_path, file_types):
            print("Operation cancelled")
            return

        # Execute detection
        self._run_detection(root_path, output_path, file_types)

    def _print_welcome(self):
        """Print welcome message."""
        print("\n" + "="*70)
        print("  Non-ASCII Character Detector")
        print("="*70)
        print("  For detecting non-ASCII characters in e-sub packages")
        print("="*70 + "\n")

    def _get_root_path(self) -> str:
        """Get root directory path.

        Returns:
            Root directory path
        """
        while True:
            path = input("Enter directory path to scan: ").strip()
            if not path:
                print("Error: Path cannot be empty, please try again")
                continue

            path = path.strip('"').strip("'")  # Remove quotes

            if not Path(path).exists():
                print(f"Error: Directory does not exist: {path}")
                retry = input("Try again? (Y/n): ").strip().lower()
                if retry == 'n':
                    raise SystemExit("User cancelled operation")
                continue

            if not Path(path).is_dir():
                print(f"Error: Not a valid directory: {path}")
                continue

            return path

    def _get_output_path(self, default_path: str) -> str:
        """Get output path.

        Args:
            default_path: Default output path

        Returns:
            Output directory path
        """
        print(f"\nOutput path (default: {default_path})")
        path = input("Enter output directory path (press Enter for default): ").strip()

        if not path:
            return default_path

        path = path.strip('"').strip("'")
        return path

    def _get_file_types(self) -> Optional[list]:
        """Get file types to scan.

        Returns:
            List of file types, or None for all
        """
        print("\nSupported file types:")
        print("  1. All (xpt, xml, txt, xsl)")
        print("  2. XPT files only")
        print("  3. Text files only (xml, txt, xsl)")
        print("  4. Custom")

        choice = input("Please select (1-4, default 1): ").strip()

        if choice == '2':
            return ['xpt']
        elif choice == '3':
            return ['xml', 'txt', 'xsl']
        elif choice == '4':
            types = input("Enter file extensions, comma-separated (e.g., xpt,xml): ").strip()
            return [t.strip() for t in types.split(',') if t.strip()]
        else:
            return None  # Use default configuration

    def _confirm_settings(self, root_path: str, output_path: str, file_types: Optional[list]) -> bool:
        """Confirm settings.

        Args:
            root_path: Root directory path
            output_path: Output directory path
            file_types: File types to scan

        Returns:
            True if confirmed, False otherwise
        """
        print("\n" + "-"*70)
        print("Detection Configuration:")
        print(f"  Scan directory: {root_path}")
        print(f"  Output directory: {output_path}")
        print(f"  File types: {file_types if file_types else 'All supported types'}")
        print("-"*70)

        confirm = input("\nConfirm and start detection? (Y/n): ").strip().lower()
        return confirm != 'n'

    def _run_detection(self, root_path: str, output_path: str, file_types: Optional[list]):
        """Execute detection.

        Args:
            root_path: Root directory path
            output_path: Output directory path
            file_types: File types to scan
        """
        print("\nStarting detection...\n")

        try:
            # Update configuration
            if file_types:
                self.config.supported_file_types = {
                    ft: self.config.supported_file_types.get(ft, 'TextDetector')
                    for ft in file_types
                }

            # Create detector and run
            self.detector = NonASCIIDetector(self.config)
            results = self.detector.run(
                root_path=root_path,
                export_excel=True,
                output_path=output_path
            )

            # Display results
            self._display_results(results, output_path)

        except KeyboardInterrupt:
            print("\n\nWarning: Detection interrupted by user")
        except Exception as e:
            print(f"\n\nError during detection: {e}")
            import traceback
            traceback.print_exc()

    def _display_results(self, results: dict, output_path: str):
        """Display detection results.

        Args:
            results: Detection results dictionary
            output_path: Output directory path
        """
        print("\n" + "="*70)
        print("Detection Complete!")
        print("="*70)

        if results:
            print(f"\nFound {len(results)} files with non-ASCII characters:")
            for filename, issues in list(results.items())[:5]:  # Show first 5
                print(f"  - {filename}: {len(issues)} issues")

            if len(results) > 5:
                print(f"  ... and {len(results) - 5} more files")
        else:
            print("\nNo non-ASCII character issues found")

        output_file = Path(output_path) / self.config.output_filename
        print(f"\nDetailed report saved to: {output_file}")
        print("="*70 + "\n")


def main():
    """CLI entry function."""
    try:
        cli = CLIInterface()
        cli.run()
    except KeyboardInterrupt:
        print("\n\nProgram exited")
    except Exception as e:
        print(f"\nError occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
