"""Demo script to show CLI interface functionality.

This script demonstrates the CLI interface workflow without requiring interactive input.
"""

import sys
import os
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Config
from main import NonASCIIDetector


def demo_cli_workflow():
    """Demonstrate the CLI workflow programmatically."""

    print("\n" + "="*70)
    print("  CLI Interface Demo - Non-ASCII Character Detector")
    print("="*70)
    print("  This demo shows what the interactive CLI does")
    print("="*70 + "\n")

    # Step 1: Simulated user input - root path
    print("Step 1: Enter directory path to scan")
    print("-" * 70)
    root_path = input("Enter directory path (or press Enter for current directory): ").strip()

    if not root_path:
        root_path = os.getcwd()
        print(f"Using current directory: {root_path}")

    root_path = root_path.strip('"').strip("'")

    if not Path(root_path).exists():
        print(f"❌ Error: Directory does not exist: {root_path}")
        return

    if not Path(root_path).is_dir():
        print(f"❌ Error: Not a valid directory: {root_path}")
        return

    print(f"✅ Valid directory: {root_path}\n")

    # Step 2: Output path
    print("Step 2: Enter output directory")
    print("-" * 70)
    print(f"Default output path: {root_path}")
    output_path = input("Enter output directory (press Enter for default): ").strip()

    if not output_path:
        output_path = root_path
        print(f"Using default: {output_path}")
    else:
        output_path = output_path.strip('"').strip("'")

    print(f"✅ Output directory: {output_path}\n")

    # Step 3: File types
    print("Step 3: Select file types to scan")
    print("-" * 70)
    print("Supported file types:")
    print("  1. All (xpt, xml, txt, xsl)")
    print("  2. XPT files only")
    print("  3. Text files only (xml, txt, xsl)")
    print("  4. Custom")

    choice = input("Please select (1-4, default 1): ").strip()

    file_types = None
    if choice == '2':
        file_types = ['xpt']
        print("✅ Selected: XPT files only")
    elif choice == '3':
        file_types = ['xml', 'txt', 'xsl']
        print("✅ Selected: Text files only")
    elif choice == '4':
        types = input("Enter file extensions, comma-separated (e.g., xpt,xml): ").strip()
        file_types = [t.strip() for t in types.split(',') if t.strip()]
        print(f"✅ Selected: {', '.join(file_types)}")
    else:
        print("✅ Selected: All supported types")

    print()

    # Step 4: Confirm settings
    print("Step 4: Confirm configuration")
    print("-" * 70)
    print("Detection Configuration:")
    print(f"  Scan directory: {root_path}")
    print(f"  Output directory: {output_path}")
    print(f"  File types: {file_types if file_types else 'All supported types'}")
    print("-" * 70)

    confirm = input("\nConfirm and start detection? (Y/n): ").strip().lower()

    if confirm == 'n':
        print("❌ Operation cancelled by user")
        return

    print("\n✅ Starting detection...\n")

    # Step 5: Execute detection
    try:
        config = Config()

        # Update configuration if file types specified
        if file_types:
            config.supported_file_types = {
                ft: config.supported_file_types.get(ft, 'TextDetector')
                for ft in file_types
            }

        # Create detector and run
        detector = NonASCIIDetector(config)
        results = detector.run(
            root_path=root_path,
            export_excel=True,
            output_path=output_path
        )

        # Step 6: Display results
        print("\n" + "="*70)
        print("✅ Detection Complete!")
        print("="*70)

        if results:
            print(f"\n📊 Found {len(results)} files with non-ASCII characters:")
            for filename, issues in list(results.items())[:5]:
                print(f"  • {filename}: {len(issues)} issues")

            if len(results) > 5:
                print(f"  ... and {len(results) - 5} more files")
        else:
            print("\n✨ No non-ASCII character issues found")

        output_file = Path(output_path) / config.output_filename
        print(f"\n📄 Detailed report saved to: {output_file}")
        print("="*70 + "\n")

    except KeyboardInterrupt:
        print("\n\n⚠️  Detection interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error during detection: {e}")
        import traceback
        traceback.print_exc()


def show_cli_features():
    """Show CLI interface features."""
    print("\n" + "="*70)
    print("  CLI Interface Features")
    print("="*70)
    print()
    print("✅ Interactive Prompts")
    print("   - Step-by-step guidance through configuration")
    print("   - Clear instructions at each step")
    print()
    print("✅ Input Validation")
    print("   - Checks directory existence")
    print("   - Validates file paths")
    print("   - Removes quotes automatically")
    print()
    print("✅ Flexible File Type Selection")
    print("   - All supported types")
    print("   - XPT files only")
    print("   - Text files only")
    print("   - Custom selection")
    print()
    print("✅ Configuration Confirmation")
    print("   - Review all settings before starting")
    print("   - Cancel option available")
    print()
    print("✅ Real-time Progress")
    print("   - See detection progress")
    print("   - Detailed logging")
    print("   - Summary of results")
    print()
    print("✅ Error Handling")
    print("   - Graceful handling of interruptions")
    print("   - Clear error messages")
    print("   - Retry options")
    print()
    print("="*70 + "\n")


def main():
    """Main demo function."""
    print("\n" + "="*70)
    print("  CLI Interface Demonstration")
    print("="*70)
    print()
    print("This demo shows how the interactive CLI interface works.")
    print()
    print("Options:")
    print("  1. Show CLI features")
    print("  2. Run interactive demo")
    print("  3. Exit")
    print()

    choice = input("Select option (1-3): ").strip()

    if choice == '1':
        show_cli_features()
    elif choice == '2':
        demo_cli_workflow()
    else:
        print("\nExiting demo. Thank you!")
        return

    print("\nDemo completed!")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Goodbye!")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
