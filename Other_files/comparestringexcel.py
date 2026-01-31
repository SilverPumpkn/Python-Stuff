def compare_strings_ignore_special_chars(string1, string2):
    # Define a set of allowed characters
    allowed_chars = set("0123456789abcdefghijklmnopqrstuvwxyz ")

    # Create a function to filter characters
    def filter_chars(s):
        return ''.join(c for c in s if c in allowed_chars)

    # Filter both strings to keep only allowed characters
    filtered_string1 = filter_chars(string1.upper())
    filtered_string2 = filter_chars(string2.upper())

    # Compare the filtered strings
    return filtered_string1 == filtered_string2

# Example usage:
string1 = "Hello, World!"
string2 = "HELLO WORLD"
result = compare_strings_ignore_special_chars(string1, string2)
print(result)  # This will print True

----------------------------------------

import pandas as pd
import re

# Define a function to filter and normalize strings
def normalize_string(s):
    allowed_chars = set("0123456789abcdefghijklmnopqrstuvwxyz ")
    s = re.sub(r'[^0-9a-z ]', '', s.lower())  # Remove special characters and convert to lowercase
    return ''.join(c for c in s if c in allowed_chars)

# Read the Excel file into a pandas DataFrame
excel_file = "your_excel_file.xlsx"
df = pd.read_excel(excel_file)

# Apply the normalize_string function to both columns
df['Column A'] = df['Column A'].apply(normalize_string)
df['Column B'] = df['Column B'].apply(normalize_string)

# Compare the strings and store the result in a new column
df['Result'] = df['Column A'] == df['Column B']

# Save the DataFrame back to the Excel file
df.to_excel(excel_file, index=False)

