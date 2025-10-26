#!/usr/bin/env python3
"""
Blue Ridge - Automated Review and Validation Tool

Main entry point for the validation system.
"""

import argparse
import sys
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from utils import setup_logging, load_config, validate_environment
from processors.html_processor import HTMLFormProcessor
from validators.validator_engine import ValidationEngine
from reporters.report_generator import ReportGenerator
from reporters.git_committer import GitCommitter


def main():
    """Main entry point for Blue Ridge validation."""
    parser = argparse.ArgumentParser(
        description="Blue Ridge - Automated validation tool"
    )
    parser.add_argument(
        "--input",
        "-i",
        required=True,
        help="Path to input HTML form file"
    )
    parser.add_argument(
        "--guide",
        "-g",
        help="Path to writing guide/standard file"
    )
    parser.add_argument(
        "--output",
        "-o",
        help="Path to output directory"
    )
    parser.add_argument(
        "--auto-commit",
        action="store_true",
        help="Automatically commit changes to git"
    )
    parser.add_argument(
        "--auto-fix",
        action="store_true",
        help="Automatically apply suggested fixes"
    )
    parser.add_argument(
        "--config",
        "-c",
        default="config/config.yaml",
        help="Path to configuration file"
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose output"
    )

    args = parser.parse_args()

    # Setup
    config = load_config(args.config)
    logger = setup_logging(config, verbose=args.verbose)

    logger.info("Starting Blue Ridge validation")

    # Validate environment
    if not validate_environment():
        logger.error("Environment validation failed. Please run setup script.")
        return 1

    try:
        # Process input form
        logger.info(f"Processing input file: {args.input}")
        processor = HTMLFormProcessor(args.input)
        form_data = processor.extract()

        # Load guide if specified, otherwise use default from config
        guide_path = args.guide or config.get("paths", {}).get("default_guide")

        # Run validation
        logger.info("Running validation engine")
        validator = ValidationEngine(config, guide_path)
        results = validator.validate(form_data)

        # Generate report
        logger.info("Generating validation report")
        reporter = ReportGenerator(config)
        report_path = reporter.generate(results, args.output)

        logger.info(f"Report generated: {report_path}")

        # Apply fixes if requested
        if args.auto_fix and results.has_fixable_issues():
            logger.info("Applying automatic fixes")
            processor.apply_fixes(results.get_fixes())
            logger.info("Fixes applied successfully")

        # Git commit if requested
        if args.auto_commit:
            logger.info("Committing changes to git")
            committer = GitCommitter(config)
            committer.commit_validation(args.input, results)
            logger.info("Changes committed successfully")

        # Print summary
        print("\n" + "="*60)
        print("VALIDATION SUMMARY")
        print("="*60)
        print(f"File: {args.input}")
        print(f"Status: {'PASSED' if results.is_valid() else 'FAILED'}")
        print(f"Errors: {results.error_count}")
        print(f"Warnings: {results.warning_count}")
        print(f"Score: {results.score}/100")
        print(f"Report: {report_path}")
        print("="*60 + "\n")

        return 0 if results.is_valid() else 1

    except Exception as e:
        logger.error(f"Validation failed: {str(e)}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
