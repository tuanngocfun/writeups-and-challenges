# Problem Statement
# You are tasked with calculating a similarity score between two lists of numbers. Each line in a text file contains two integers separated by a space.
# The first integer belongs to the left list, and the second belongs to the right list.
# The similarity score is calculated by iterating through each number in the left list and summing up the product of the number and the count of its occurrences in the right list.

# Analysis of the Problem
# - Input: A file containing two space-separated integers per line, representing the left and right lists.
# - Task: Calculate a similarity score by iterating over the left list, checking how many times each number appears in the right list, multiplying the left-list number by its count in the right list, and summing these values.
# - Output: The similarity score, a single integer value.

# Steps to Solve
# 1. Read the input file line by line and parse the integers into two separate lists: `left_list` and `right_list`.
# 2. Use a `Counter` from the `collections` module to count occurrences of each number in the `right_list`.
# 3. Iterate through the `left_list` and calculate the contribution of each number to the similarity score using the formula: `number * count_in_right_list`.
# 4. Sum up all contributions to obtain the final similarity score.

# Pseudocode
# 1. Open the input file and read all lines.
# 2. Initialize two empty lists: `left_list` and `right_list`.
# 3. For each line in the file:
#    a. Split the line into two integers.
#    b. Append the first integer to `left_list` and the second to `right_list`.
# 4. Use `Counter` to count occurrences of numbers in `right_list`.
# 5. Initialize `similarity_score` to 0.
# 6. For each number in `left_list`:
#    a. Get its count in `right_list` using the counter.
#    b. Multiply the number by its count and add the result to `similarity_score`.
# 7. Print the `similarity_score`.

# Code Implementation

from collections import Counter

# Step 1: Read input from the file
def read_input(file_path):
    left_list = []
    right_list = []
    
    with open(file_path, 'r') as file:
        for line in file:
            if line.strip():  # Skip empty lines
                left, right = map(int, line.split())
                left_list.append(left)
                right_list.append(right)
    
    return left_list, right_list

# Step 2: Calculate similarity score
def calculate_similarity_score(left_list, right_list):
    right_count = Counter(right_list)  # Count occurrences in right list
    similarity_score = 0

    for number in left_list:
        similarity_score += number * right_count.get(number, 0)  # Multiply by count and add to score

    return similarity_score

# Main function
def main():
    # File path for input
    file_path = 'input.txt'

    # Step 1: Read input
    left_list, right_list = read_input(file_path)

    # Step 2: Calculate similarity score
    similarity_score = calculate_similarity_score(left_list, right_list)

    # Step 3: Output the result
    print("Similarity Score:", similarity_score)

if __name__ == "__main__":
    main()

# Explanation of Code
# - `read_input`: This function reads the file line by line, splits each line into two integers, and populates the `left_list` and `right_list`.
# - `calculate_similarity_score`: This function computes the similarity score using a Counter to efficiently count occurrences in `right_list`.
# - `main`: Orchestrates the process by reading the input, calculating the score, and printing the result.

# Complexity Analysis
# 1. Reading the file: O(n), where n is the number of lines in the file.
# 2. Counting occurrences in the `right_list`: O(m), where m is the length of the `right_list`.
# 3. Calculating the similarity score: O(n), where n is the length of the `left_list`.
# Overall complexity: O(n + m).
# Space complexity: O(m) for storing the counter of the `right_list`.

# Usage
# 1. Place the provided input data into a file named `input.txt`.
# 2. Run the script using Python.
# 3. The similarity score will be printed to the console.
