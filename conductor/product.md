# Initial Concept
A tool to remove comments from source code.

# Product Guide: comment-clean

## Vision
'comment-clean' is a CLI tool designed for developers to enhance the quality of AI-generated code by stripping useless comments. It provides fine-grained control over comment removal through range-based and symbol-based cleaning, ensuring that the resulting code remains clean, readable, and well-formatted.

## Target Users
- **Developers**: Primarily those working with AI-generated code who need to remove redundant or unhelpful comments to maintain high code quality standards.

## Core Features
- **Range-based Cleaning**: Strip comments within specific line ranges (e.g., 'main.py#22-33').
- **Symbol-based Cleaning**: Target comments associated with specific code symbols (e.g., 'main.ts@getUserInfo').
- **Operation Modes**:
    - **Clean (Default)**: Directly remove comments from the file.
    - **Preview Mode**: View the code without comments without modifying the source.
    - **Diff Mode**: Show a side-by-side comparison of the code before and after comment removal.
    - **Interactive Mode**: Prompt the user to confirm each comment removal.

## Constraints & Behaviors
- **Formatting Preservation**: Strict adherence to source code indentation and formatting. The tool must not alter the non-comment structure of the code.

## Goals
- **User-friendly CLI**: Intuitive interface with clear help messages and error handling.
- **Language-agnostic Accuracy**: Accurate parsing of comments across multiple programming languages (Python, TypeScript, etc.).
