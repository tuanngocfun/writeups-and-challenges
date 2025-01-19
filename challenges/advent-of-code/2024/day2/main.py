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

