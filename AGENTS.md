# Project Rules & Conventions for Codex

## Project Overview
A lightweight Python utility and Streamlit web app that extracts vendor names, dates, and total amounts from messy receipt text/OCR output and exports them to clean CSV files.

## Architecture & Directory Rules
- `src/parser.py`: Core regex and heuristic parsing logic. Must remain pure Python with zero UI dependencies.
- `src/app.py`: Streamlit frontend for uploading receipt text and downloading CSVs.
- `tests/`: Pytest suite covering all parser edge cases.

## Coding Standards
- Follow PEP 8 formatting and include Python type hints on all functions.
- Never hardcode file paths; use `pathlib.Path` or in-memory streams (`io.StringIO`).
- Keep functions small, single-purpose, and documented with docstrings.

## Verification & Testing
- Run `pytest` before committing any changes to `src/`.
- All new regex patterns must include at least two unit tests (one valid match, one malformed edge case).
