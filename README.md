Mad Libs Generator

    A Python-based Mad Libs generator that allows you to create stories with placeholders, filled either by user inputs or automatically with a random word engine.

Designed with clean architecture:

    - Core logic is pure and testable
    - Randomness is seeded and deterministic
    - Fully extensible for CLI, web, or API integration

Features

    - Template-driven Mad Libs with placeholders like {noun}, {verb}, {adjective}
    - Strict mode: all placeholders must be explicitly provided
    - Randomized mode: missing placeholders can be automatically filled with a random word engine
    - Seedable randomness for reproducible outputs
    - Fully testable core logic
    - Clear errors for missing or extra placeholders

Easily extensible for:

    - Word pools
    - Grammar-aware placeholders (verb_past, noun_plural)
    - REST API, CLI, or web integration

Installation

Clone the repository:

    - git clone <repo-url>
    - cd MadLibs_Generator

Install dependencies (Pytest for tests):

 - pip install -r requirements.txt

How to Play
    - python madlibs.py

The Mad Libs generator itself has no external dependencies.

File Structure
MadLibs_Generator/
├─ madlibs.py           # Core library (template + random word engine)
├─ tests/
│  └─ test_madlibs.py   # Unit tests
├─ README.md