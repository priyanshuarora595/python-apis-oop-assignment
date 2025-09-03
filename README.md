# Python APIs & OOP Assignment

This repository contains Python scripts demonstrating Object-Oriented Programming (OOP) concepts and basic API interactions. Each script in the `src/` folder is self-contained and can be run independently.

## Folder Structure

- `src/` — Contains all assignment scripts (OOP and API examples)
- `tests/smoke_tests.py` — Simple runner to check all scripts for import/runtime errors
- `requirements.txt` — List of required Python packages

## Prerequisites

- Python 3.10+
- Recommended: Create and activate a virtual environment

## Installation

1. **Clone the repository:**
   ```sh
   git clone https://github.com/priyanshuarora595/python-apis-oop-assignment.git
   cd python-apis-oop-assignment
   ```
2. **(Optional) Create a virtual environment:**
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

## Running Individual Scripts

Each script in `src/` can be run directly:
```sh
python src/q01_oop_book_basics.py
python src/q06_requests_get.py
# ...and so on
```

## Running All Scripts & Smoke Tests

To check all scripts for errors, run the smoke test:
```sh
python tests/smoke_tests.py
```
This will execute each script and report any failures.

## Notes
- Some scripts (API examples) require internet access.
- If you encounter errors, ensure all dependencies from `requirements.txt` are installed.

## Contact
For questions, reach out to the repository owner.
