# Text Editor with Undo

A simple command-line text editor in Python that supports:

- adding one character at a time
- deleting the last character
- undoing the last add/delete operation

The implementation uses a stack-based undo approach:

- `text` stores the current characters
- `operation_stack` stores prior operations to support undo

## Project Files

- `main.py`: CLI app and `TextEditor` implementation
- `test_main.py`: unit tests using Python built-in `unittest`
- `algorithm_flowchart.mmd`: Mermaid flowchart for algorithm explanation

## Requirements

- Python 3.13+

## Run the Application

From the project root:

```powershell
python .\main.py
```

### Supported Commands

- `add <char>`: add exactly one character
- `<char>`: shortcut to add one character
- `delete`: remove the last character
- `undo`: undo the most recent add/delete
- `show`: print current text
- `help`: show command help
- `quit`: exit the app

## Run Tests (unittest)

Verbose test run:

```powershell
python -m unittest -v
```

## Test Coverage Summary

Normal cases:

- add characters builds expected text
- delete removes only the last character
- undo reverts a recent add

Edge cases:

- delete on empty text keeps state unchanged
- undo with empty history keeps state unchanged
- undo after delete restores the deleted character
