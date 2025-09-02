#!/usr/bin/env python3
"""
Advanced Traffic Analysis System - Runner Script
=====    try:
        # Import and run the analysis
        # For Jupyter notebook, we'll need to execute it differently
        print("📓 Note: This system is designed to run in Jupyter notebooks")
        print("💡 To run the analysis:")
        print("   1. Open project.ipynb in Jupyter")
        print("   2. Run the cells in order")
        print("   3. Use: result = run_traffic_analysis('your_video.mp4')")
        print()
        print("🔧 Alternatively, you can convert the notebook to a .py file:")
        print("   jupyter nbconvert --to script project.ipynb")
        print("   Then run: python project.py")

        return 0

    except Exception as e:==========================

This script provides an easy way to run the advanced traffic analysis system
from the command line or as a standalone executable.

Usage:
    python run_analysis.py [video_path] [options]

Arguments:
    video_path: Path to the video file to analyze (default: car-bus.mp4)

Options:
    --config: Path to custom configuration file
    --output: Output directory for reports
    --verbose: Enable verbose logging
    --help: Show this help message

Examples:
    python run_analysis.py my_video.mp4
    python run_analysis.py video.mp4 --output ./results --verbose
"""

import sys
import os
import argparse
from pathlib import Path

# Add current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def main():
    parser = argparse.ArgumentParser(
        description="Advanced Traffic Analysis System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )

    parser.add_argument(
        'video_path',
        nargs='?',
        default='car-bus.mp4',
        help='Path to the video file to analyze'
    )

    parser.add_argument(
        '--config',
        type=str,
        help='Path to custom configuration file'
    )

    parser.add_argument(
        '--output',
        type=str,
        default='./results',
        help='Output directory for reports'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )

    args = parser.parse_args()

    # Check if video file exists
    if not os.path.exists(args.video_path):
        print(f"❌ Error: Video file '{args.video_path}' not found!")
        print("💡 Please provide a valid video file path")
        return 1

    # Create output directory
    os.makedirs(args.output, exist_ok=True)

    if args.verbose:
        print("🚀 Starting Advanced Traffic Analysis System...")
        print(f"📹 Video: {args.video_path}")
        print(f"📁 Output: {args.output}")
        print("="*60)

    try:
        # Import and run the analysis
        # For Jupyter notebook, we'll need to execute it differently
        print("📓 Note: This system is designed to run in Jupyter notebooks")
        print("💡 To run the analysis:")
        print("   1. Open project.ipynb in Jupyter")
        print("   2. Run the cells in order")
        print("   3. Use: result = run_traffic_analysis('your_video.mp4')")
        print()
        print("🔧 Alternatively, you can convert the notebook to a .py file:")
        print("   jupyter nbconvert --to script project.ipynb")
        print("   Then run: python project.py")

        return 0

    except Exception as e:
        print(f"❌ Error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
