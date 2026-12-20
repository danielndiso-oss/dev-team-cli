# Dev Team Project Management CLI Tool

A simple Python command-line application for managing developers, their software projects, and tasks with automatic local JSON persistence.

## Features

- Add and list users.
- Create projects assigned to specific users.
- View all projects and tasks (or filter by user).
- Add tasks to projects.
- Mark tasks as completed.
- Save and load all data automatically using a local JSON file.
- Display clean, formatted tables in the terminal using Rich.
- Validate inputs and handle missing or corrupted data files safely.

## Technologies Used

- Python 3.10+
- Object-Oriented Programming (`BaseEntity`, `User`, `Project`, `Task`)
- Argparse (CLI commands & help messages)
- JSON (local data persistence)
- Rich (formatted terminal tables and colored output)
- Pytest (unit testing)
- Pipenv (dependency management)

## Project Structure

```text
dev-team-cli/
├── data/
│   └── data.json
├── models/
│   ├── __init__.py
│   └── entities.py
├── tests/
│   └── test_app.py
├── utils/
│   ├── __init__.py
│   └── storage.py
├── main.py
├── Pipfile
├── Pipfile.lock
├── pyproject.toml
└── README.md
```

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/danielndiso-oss/dev-team-cli.git](https://github.com/danielndiso-oss/dev-team-cli.git)
   ```
2. Move into the project directory:
   ```bash
   cd dev-team-cli
   ```
3. Install dependencies and activate the virtual environment:
   ```bash
   pipenv install
   pipenv shell
   ```

## Usage

View all available commands:
```bash
python main.py --help
```

### Add a user
```bash
python main.py add-user --name "Maya"
```

### List users
```bash
python main.py list-users
```

### Add a project
```bash
python main.py add-project --user "Maya" --title "Budget App"
```

### List projects and tasks
```bash
python main.py list-projects
```
Filter by a specific user:
```bash
python main.py list-projects --user "Maya"
```

### Add a task
```bash
python main.py add-task --project "Budget App" --title "Add expense tracker"
```

### Complete a task
```bash
python main.py complete-task --project "Budget App" --title "Add expense tracker"
```

## Running Tests

Run the test suite with:
```bash
pipenv run pytest -v
```
Or, if running without `pyproject.toml` configured:
```bash
pipenv run python -m pytest -v
```

## Data Storage

All users, projects, and tasks are automatically saved to `data/data.json` whenever changes are made. If the file does not exist or becomes corrupted, the tool safely starts with an empty list instead of crashing.

## Known Limitations

- Data is stored locally in a JSON file rather than a database.
- The tool runs in the command line and does not have a graphical interface.
- Users and projects are looked up by name/title (case-insensitive).

