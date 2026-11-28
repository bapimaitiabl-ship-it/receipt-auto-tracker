# Codex Evidence Pack

## Problem Statement
Manually typing receipt totals and dates into expense spreadsheets is repetitive and error-prone. This tool parses unstructured receipt text into downloadable CSVs.

## Lifecycle Stages & Model Discipline

| Stage | Objective | Model & Reasoning Effort | Evidence / Commit |
| :--- | :--- | :--- | :--- |
| **1. Understand** | Defined problem scope, receipt formats, and regex edge cases. | High reasoning (Planning) | Initial design notes & `AGENTS.md` |
| **2. Plan** | Designed modular split between `parser.py` and `app.py`. | High reasoning | Architecture commit |
| **3. Scaffold** | Generated repo structure, `requirements.txt`, and `AGENTS.md`. | Standard / fast execution | Repo initialization commit |
| **4. Implement** | Built regex extraction and Streamlit UI (`src/`). | Standard coding model | Core feature commits |
| **5. Test** | Created `tests/test_parser.py` covering valid & malformed inputs. | Standard coding model | Pytest suite commit |
| **6. Debug & Refine** | Fixed comma-separated currency parsing (e.g., `₹1,250.50`). | Medium-high reasoning | Bugfix commit |
| **7. Deploy** | Deployed live app to Streamlit Community Cloud. | Standard execution | Live URL in `README.md` |
| **8. Automate** | Configured GitHub Actions (`automate.yml`) to run tests on push. | Standard execution | CI workflow commit |
