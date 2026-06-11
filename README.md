# Maze Solver

Interactive maze generator and solver built with Python and Tkinter, featuring randomized maze creation and automated pathfinding visualization. 

## Getting Started

1. **Clone the repository**:
```bash
git clone https://github.com/Roshani-Udupa/maze_solver.git
cd maze-solver
```


2. **Run the Application:**
```bash
uv run main.py
```

## Running Tests

To execute the unit tests included in the project, run:

```bash
uv run -m unittest
```

## Contributing

Contributions are welcome! Please follow these guidelines before submitting a pull request:

* **Linting & Formatting:** We use `ruff` to keep the codebase clean and consistent.
* **Run Check:** `ruff check`
* **Run Format:** `ruff format`

Ensure your code passes all checks and tests before opening a PR.

## Project Structure

```text
├── component.py      # Core maze and cell components
├── main.py           # Application entrypoint and Tkinter GUI
├── test.py           # Unit tests
├── pyproject.toml    # Project configuration and dependencies
└── uv.lock           # Locked dependency versions
```