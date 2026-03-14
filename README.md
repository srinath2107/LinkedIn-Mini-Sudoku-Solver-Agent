# LinkedIn Mini Sudoku Solver Agent

This project provides an automated solution to solve mini Sudoku puzzles on LinkedIn using Playwright for browser automation.

## Features

- **Sudoku Solver**: Implements a backtracking algorithm to solve 6x6 mini Sudoku puzzles.
- **Browser Automation**: Uses Playwright to interact with the LinkedIn mini Sudoku game.
- **Session Management**: Supports saving and reusing login sessions for seamless automation.

## Versions

- **v1**: Basic Sudoku solver without login automation. Assumes the user is already logged in.
- **v2**: Includes login automation script to save authentication state.

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/srinath2107/LinkedIn-Mini-Sudoku-Solver-Agent.git
   cd LinkedIn-Mini-Sudoku-Solver-Agent
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   playwright install
   ```

## Setup

For version 2 (with login):
1. Run the login script to authenticate and save the session:
   ```
   python v2/login.py
   ```
   This will open a browser window. Log in manually within 2 minutes, and the session will be saved to `auth.json`.

## Usage

- **Version 1**: Run the basic solver (ensure you're logged in to LinkedIn in your browser):
  ```
  python v1/bot.py
  ```

- **Version 2**: Run the solver with saved authentication:
  ```
  python v2/sudoku_solver.py
  ```

The script will navigate to the LinkedIn mini Sudoku page, extract the puzzle, solve it, and fill in the answers automatically.

## Requirements

- Python 3.7+
- Playwright
- LinkedIn account

## Disclaimer

This tool is for educational purposes only. Automating interactions on LinkedIn may violate their terms of service. Use at your own risk.
