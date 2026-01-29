"""Main program for non-ASCII character detector.

This module coordinates all components to perform the complete detection workflow.
"""

import argparse
import logging
from pathlib import Path
from typing import Dict, List, Optional
import sys
import os

# Add current directory to path for imports
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    application_path = sys._MEIPASS
else:
    # Running as script
    application_path = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, application_path)

from config.config import Config
from core.file_scanner import FileScanner
from detectors.xpt_detector import XPTDetector
from detectors.text_detector import TextDetector
from exporters.excel_exporter import ExcelExporter


class NonASCIIDetector:
    """Non-ASCII character detector main class - coordinates all modules."""

    def __init__(self, config: Optional[Config] = None):
        """Initialize detector.

        Args:
            config: Configuration object (uses default if None)
        """
        self.config = config or Config()
        self._setup_logging()
        self._initialize_components()

    def _setup_logging(self):
        """Set up logging."""
        logging.basicConfig(
            level=getattr(logging, self.config.log_level),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.config.log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def _initialize_components(self):
        """Initialize all components."""
        self.scanner = FileScanner(self.config)
        self.detectors = {
            'XPTDetector': XPTDetector(self.config),
            'TextDetector': TextDetector(self.config)
        }
        self.exporter = ExcelExporter(self.config)

    def run(
        self,
        root_path: str,
        export_excel: bool = True,
        output_path: Optional[str] = None
    ) -> Dict[str, List]:
        """Execute detection workflow.

        Args:
            root_path: Root directory path
            export_excel: Whether to export to Excel
            output_path: Output path (defaults to root_path)

        Returns:
            Detection results dictionary {filename: [DetectionResult]}
        """
        self.logger.info(f"Starting detection in: {root_path}")

        # 1. Scan files
        file_list = self._scan_files(root_path)

        # 2. Detect each file
        detection_results = self._detect_files(file_list)

        # 3. Export results
        if export_excel:
            output_path = output_path or root_path
            self._export_results(file_list, detection_results, output_path)

        # 4. Print summary
        self._print_summary(file_list, detection_results)

        return detection_results

    def _scan_files(self, root_path: str) -> List:
        """Scan files.

        Args:
            root_path: Root directory path

        Returns:
            List of FileInfo objects
        """
        self.logger.info("Scanning directory...")
        file_list = self.scanner.scan_directory(
            root_path,
            file_types=list(self.config.supported_file_types.keys()),
            exclude_patterns=self.config.exclude_patterns
        )
        self.logger.info(f"Found {len(file_list)} files to process")
        return file_list

    def _detect_files(self, file_list: List) -> Dict[str, List]:
        """Detect files.

        Args:
            file_list: List of FileInfo objects

        Returns:
            Detection results dictionary
        """
        self.logger.info("Detecting non-ASCII characters...")
        detection_results = {}

        for i, file_info in enumerate(file_list, 1):
            self.logger.info(f"Processing [{i}/{len(file_list)}]: {file_info.filename}")

            detector_name = self.config.supported_file_types.get(file_info.fileext)
            if detector_name and detector_name in self.detectors:
                try:
                    detector = self.detectors[detector_name]
                    results = detector.detect(file_info.filepath)

                    if results:
                        detection_results[file_info.filename] = results
                        self.logger.info(f"  Found {len(results)} non-ASCII issues")
                    else:
                        self.logger.info(f"  No issues found")

                except Exception as e:
                    self.logger.error(f"  Error processing file: {e}")
            else:
                self.logger.warning(f"  No detector available for {file_info.fileext} files")

        return detection_results

    def _export_results(self, file_list: List, detection_results: Dict, output_path: str):
        """Export results.

        Args:
            file_list: List of FileInfo objects
            detection_results: Detection results dictionary
            output_path: Output directory path
        """
        self.logger.info("Exporting results to Excel...")
        try:
            output_file = self.exporter.export(file_list, detection_results, output_path)
            self.logger.info(f"Results exported to: {output_file}")
        except Exception as e:
            self.logger.error(f"Failed to export results: {e}")

    def _print_summary(self, file_list: List, detection_results: Dict):
        """Print summary.

        Args:
            file_list: List of FileInfo objects
            detection_results: Detection results dictionary
        """
        total_files = len(file_list)
        files_with_issues = len(detection_results)
        total_issues = sum(len(results) for results in detection_results.values())

        print("\n" + "="*60)
        print("DETECTION SUMMARY")
        print("="*60)
        print(f"Total files scanned: {total_files}")
        print(f"Files with non-ASCII characters: {files_with_issues}")
        print(f"Total non-ASCII issues found: {total_issues}")
        print("="*60 + "\n")


def main():
    """Command line entry point."""
    parser = argparse.ArgumentParser(
        description='Detect non-ASCII characters in e-sub package files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python main.py "./data/esub_package"

  # Specify output directory
  python main.py "./data/esub_package" --output "./output"

  # Use custom configuration
  python main.py "./data/esub_package" --config config.yaml

  # Don't export to Excel
  python main.py "./data/esub_package" --no-export
        """
    )

    parser.add_argument(
        'root_path',
        type=str,
        help='Root directory path to scan'
    )
    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='Output directory path (default: same as root_path)'
    )
    parser.add_argument(
        '--no-export',
        action='store_true',
        help='Do not export results to Excel'
    )
    parser.add_argument(
        '--config',
        type=str,
        default=None,
        help='Path to configuration file (YAML or JSON)'
    )
    parser.add_argument(
        '--log-level',
        type=str,
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default='INFO',
        help='Logging level'
    )

    args = parser.parse_args()

    # Load configuration
    if args.config:
        config = Config.from_file(args.config)
    else:
        config = Config()

    # Override log level
    if args.log_level:
        config.log_level = args.log_level

    # Execute detection
    detector = NonASCIIDetector(config)
    detector.run(
        root_path=args.root_path,
        export_excel=not args.no_export,
        output_path=args.output
    )


if __name__ == '__main__':
    main()
