import pandas as pd
import re


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    """
    Adds a new column to the DataFrame based on a mathematical operation (+, -, *)
    between two existing columns.

    Validates that column names contain only letters and underscores.
    Returns an empty DataFrame if validation fails.
    """

    # 1. Validation of the new column name
    if not re.match(r"^[a-zA-Z_]+$", new_column):
        return pd.DataFrame()

    # 2. Finding the mathematical operator
    match = re.search(r"([\+\-\*])", role)
    if not match:
        return pd.DataFrame()

    # 3. Getting the operator from the first group of the regex match
    operator = match.group(1)

    # 4. Separation of the string into two column names
    segments = role.split(operator)

    # 5. Checking if there are exactly two parts of the equation
    if len(segments) != 2:
        return pd.DataFrame()

    # 6. Clearing spaces from the column names
    col1 = segments[0].strip()
    col2 = segments[1].strip()

    # 7. Validation of source column names (same requirement as for new_column)
    if not re.match(r"^[a-zA-Z_]+$", col1) or not re.match(r"^[a-zA-Z_]+$", col2):
        return pd.DataFrame()

    # 8. Check if these columns actually exist in the DataFrame
    if col1 not in df.columns or col2 not in df.columns:
        return pd.DataFrame()

    # 9. Creating a copy to avoid modifying the original DataFrame
    df_result = df.copy()

    # 10. Performing the mathematical operation and adding the new column
    try:
        if operator == "+":
            df_result[new_column] = df[col1] + df[col2]
        elif operator == "-":
            df_result[new_column] = df[col1] - df[col2]
        elif operator == "*":
            df_result[new_column] = df[col1] * df[col2]
    except Exception:
        return pd.DataFrame()

    return df_result
