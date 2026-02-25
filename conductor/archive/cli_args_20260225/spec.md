# Specification: CLI Argument Parsing

## Overview
Implement the command-line interface for Comment Clean using the click framework. This track focuses on parsing basic flags, positional file arguments, and range-based targeting patterns.

## Functional Requirements
- **Standard Flags**:
  - Implement --help to display usage information.
  - Implement --version to display the current application version.
- **Input Parsing**:
  - Support positional arguments for single or multiple File Paths.
  - Support the Range Pattern for targeting specific lines within a file (e.g., filename.py#10-20).
- **Operation Modes**:
  - Default to Clean Mode, which performs in-place comment removal on the targeted files/ranges.
- **Error Handling**:
  - Implement Strict/Friendly Failure: provide clear, actionable error messages for malformed input or non-existent files and then exit.

## Acceptance Criteria
- Running comment-clean --help prints the correct usage instructions.
- Running comment-clean --version prints the application version (e.g., 0.1.0).
- The parser correctly identifies a simple file path argument.
- The parser correctly splits a range-pattern argument into a file path and a line range (start/end).
- Providing a malformed range or a missing file results in a helpful error message and a non-zero exit code.

## Out of Scope
- Symbol-based targeting (@symbol).
- Preview, Diff, and Interactive operation modes.
- Directory-level recursive cleaning (unless handled as multiple individual file paths).
