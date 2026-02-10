# Pandas Virtual Column Processor

Solution for a recruitment task regarding logical operations on Pandas DataFrames.

## Overview
The script adds a virtual column to a DataFrame based on a string formula (e.g., `"col_a + col_b"`).
It validates input column names and handles basic arithmetic operations (`+`, `-`, `*`).

## Project Structure
- `solution.py`: Main function `add_virtual_column`.
- `test_virtual_column.py`: Unit tests.
- `requirements.txt`: Dependencies.

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run tests:**
    ```bash
    pytest -v
    ```

## Author
### Marcin Jarema