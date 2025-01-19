# Safe Reports Analysis

## Problem Statement
The engineers at the Red-Nosed reactor require your help analyzing unusual data reports. Each report is a list of numbers (levels). A report is considered **safe** if the following conditions are met:

1. The levels are either **strictly increasing** or **strictly decreasing**.
2. Any two adjacent levels differ by at least 1 and at most 3.

For example:
```
7 6 4 2 1 (Safe: Decreasing by 1 or 2)
1 2 7 8 9 (Unsafe: 2 -> 7 increases by 5)
9 7 6 2 1 (Unsafe: 6 -> 2 decreases by 4)
1 3 2 4 5 (Unsafe: 3 -> 2 switches direction)
```
The task is to count the number of safe reports in the provided dataset.

## Steps to Solve
1. **Input Preparation:** Place the dataset in a file named `input.txt`.
2. **Process Each Report:**
   - Read the levels from the file.
   - Determine if they are strictly increasing or decreasing with differences between 1 and 3.
3. **Count Safe Reports:** Sum all reports that satisfy the safety conditions.
4. **Output Result:** Print the total count of safe reports.

## Pseudocode
```plaintext
function is_safe(report):
    levels = parse report into list of integers

    increasing = true if all adjacent differences are in range (1, 3) and levels are strictly increasing
    decreasing = true if all adjacent differences are in range (1, 3) and levels are strictly decreasing

    return increasing or decreasing

function main():
    read all reports from "input.txt"
    count = 0

    for each report in reports:
        if is_safe(report):
            count += 1

    print count
```

## Code Explanation
### Function: `is_safe`
- **Input:** A single report (string of space-separated integers).
- **Output:** `True` if the report is safe; otherwise, `False`.
- **Logic:**
  - Parse the report into a list of integers.
  - Use `all` with a generator expression to validate the conditions for both increasing and decreasing sequences.

### Main Logic
- Open and read all reports from `input.txt`.
- Use a list comprehension with the `is_safe` function to filter safe reports.
- Count and print the number of safe reports.

### Complexity Analysis
1. **Time Complexity:**
   - Let `n` be the number of reports and `m` be the average number of levels per report.
   - Parsing levels: `O(m)`.
   - Checking conditions: `O(m)`.
   - Total: `O(n * m)`.
2. **Space Complexity:**
   - Input storage: `O(n * m)`.
   - Temporary storage for parsing: `O(m)`.
   - Total: `O(n * m)`.

## Full Code
```python
def is_safe(report):
    # Convert report into a list of integers
    levels = list(map(int, report.split()))

    # Check if the levels are either strictly increasing or strictly decreasing
    increasing = all(0 < levels[i] - levels[i - 1] <= 3 for i in range(1, len(levels)))
    decreasing = all(0 < levels[i - 1] - levels[i] <= 3 for i in range(1, len(levels)))

    return increasing or decreasing

# Read puzzle input from a file
with open('input.txt', 'r') as f:
    reports = f.readlines()

# Count the number of safe reports
safe_count = sum(1 for report in reports if is_safe(report))

print(f"Number of safe reports: {safe_count}")
```

## How to Use
1. Save your dataset in `input.txt`.
2. Run the Python script.
3. The script will output the number of safe reports.

## Example Input
```
7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
```

## Example Output
```
Number of safe reports: 2
```


