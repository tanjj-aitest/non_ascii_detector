"""Excel exporter module.

This module provides functionality to export detection results to Excel files.
"""

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.hyperlink import Hyperlink
from pathlib import Path
from typing import Dict, List
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class ExportError(Exception):
    """Raised when export process encounters an error."""
    pass


class ExcelExporter:
    """Excel exporter - exports detection results to Excel files."""

    def __init__(self, config):
        """Initialize Excel exporter.

        Args:
            config: Configuration object
        """
        self.config = config

    def export(
        self,
        file_list: List,
        detection_results: Dict[str, List],
        output_path: str
    ) -> str:
        """Export detection results to Excel.

        Args:
            file_list: List of FileInfo objects
            detection_results: Detection results dictionary {filename: [DetectionResult]}
            output_path: Output directory path

        Returns:
            Generated Excel file path

        Raises:
            ExportError: If export fails
        """
        output_file = Path(output_path) / self.config.output_filename

        try:
            # Create file list sheet
            self._create_file_list_sheet(file_list, detection_results, output_file)

            # Create detail sheets for each file with issues
            self._create_detail_sheets(detection_results, output_file)

            # Format Excel
            self._format_excel(output_file)

            return str(output_file)

        except Exception as e:
            raise ExportError(f"Failed to export results: {e}")

    def _create_file_list_sheet(
        self,
        file_list: List,
        detection_results: Dict,
        output_file: Path
    ):
        """Create file list sheet.

        Args:
            file_list: List of FileInfo objects
            detection_results: Detection results
            output_file: Output file path
        """
        # Prepare data
        data = []
        for file_info in file_list:
            has_error = file_info.filename in detection_results
            data.append({
                'File Path': file_info.filedir,
                'File Name': file_info.filename,
                'Has Error': 'Y' if has_error else 'N'
            })

        df = pd.DataFrame(data)

        # Write to Excel
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='FilePath', index=False)

    def _create_detail_sheets(
        self,
        detection_results: Dict[str, List],
        output_file: Path
    ):
        """Create detail detection result sheets.

        Args:
            detection_results: Detection results dictionary
            output_file: Output file path
        """
        with pd.ExcelWriter(
            output_file,
            engine='openpyxl',
            mode='a',
            if_sheet_exists='replace'
        ) as writer:
            for filename, results in detection_results.items():
                # Convert to DataFrame
                data = [result.to_dict() for result in results]
                df = pd.DataFrame(data)

                # Sanitize sheet name (Excel limitations)
                sheet_name = self._sanitize_sheet_name(filename)

                # Write to sheet
                df.to_excel(writer, sheet_name=sheet_name, index=False)

    def _format_excel(self, output_file: Path):
        """Format Excel file.

        - Set column widths
        - Add filters
        - Freeze first row
        - Set hyperlinks
        - Apply styles

        Args:
            output_file: Excel file path
        """
        wb = load_workbook(output_file)

        # Format FilePath sheet
        if 'FilePath' in wb.sheetnames:
            ws = wb['FilePath']
            self._format_file_list_sheet(ws, wb)

        # Format detail sheets
        for sheet_name in wb.sheetnames:
            if sheet_name != 'FilePath':
                ws = wb[sheet_name]
                self._format_detail_sheet(ws)

        wb.save(output_file)

    def _format_file_list_sheet(self, ws, wb):
        """Format file list sheet.

        Args:
            ws: Worksheet object
            wb: Workbook object
        """
        # Set header style
        header_fill = PatternFill(start_color='ADD8E6', end_color='ADD8E6', fill_type='solid')
        header_font = Font(bold=True)

        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font

        # Set column widths
        ws.column_dimensions['A'].width = 60  # File Path
        ws.column_dimensions['B'].width = 30  # File Name
        ws.column_dimensions['C'].width = 10  # Has Error

        # Freeze first row
        ws.freeze_panes = 'A2'

        # Add auto filter
        ws.auto_filter.ref = ws.dimensions

        # Add hyperlinks
        for row in range(2, ws.max_row + 1):
            has_error = ws.cell(row, 3).value  # Has Error column
            if has_error == 'Y':
                filename = ws.cell(row, 2).value
                sheet_name = self._sanitize_sheet_name(filename)
                if sheet_name in wb.sheetnames:
                    cell = ws.cell(row, 2)
                    # Create hyperlink to another sheet using location parameter
                    cell.hyperlink = Hyperlink(ref=cell.coordinate, location=f"'{sheet_name}'!A2", display=filename)
                    cell.font = Font(color='0000FF', underline='single')

    def _format_detail_sheet(self, ws):
        """Format detail sheet.

        Args:
            ws: Worksheet object
        """
        # Set header style
        header_fill = PatternFill(start_color='ADD8E6', end_color='ADD8E6', fill_type='solid')
        header_font = Font(bold=True)

        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font

        # Auto-adjust column widths
        for column in ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width

        # Freeze first row
        ws.freeze_panes = 'A2'

        # Add auto filter
        ws.auto_filter.ref = ws.dimensions

    def _sanitize_sheet_name(self, filename: str) -> str:
        """Sanitize sheet name (Excel limitations: max 31 chars, no special chars).

        Args:
            filename: File name

        Returns:
            Sanitized sheet name
        """
        # Keep the full filename (including extension) if possible
        name = filename

        # Remove invalid characters
        invalid_chars = ['\\', '/', '*', '?', ':', '[', ']']
        for char in invalid_chars:
            name = name.replace(char, '_')

        # Limit length (Excel max is 31 characters)
        if len(name) > 31:
            # Try to keep extension if possible
            stem = Path(filename).stem
            ext = Path(filename).suffix
            if len(stem) + len(ext) > 31:
                # Truncate stem but keep extension
                max_stem_len = 31 - len(ext) - 3  # -3 for "..."
                name = stem[:max_stem_len] + '...' + ext
            else:
                name = name[:28] + '...'

        return name
