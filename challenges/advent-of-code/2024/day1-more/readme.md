# **Problem Statement**

You are tasked with calculating a similarity score between two lists of numbers. Each line in a text file contains two integers separated by a space:

- The first integer belongs to the **left list**.
- The second integer belongs to the **right list**.

The **similarity score** is calculated as follows:

1. Iterate through each number in the left list.
2. Check how many times each number appears in the right list.
3. Multiply the number by its count in the right list.
4. Sum these products to obtain the total similarity score.

---

## **Analysis of the Problem**

### **Input**
- A file containing two space-separated integers per line, representing the left and right lists.

### **Output**
- A single integer value: the similarity score.

### **Task Breakdown**
1. Parse the input file into two separate lists (`left_list` and `right_list`).
2. Count the occurrences of each number in the right list.
3. Calculate the similarity score by iterating through the left list and summing up the contributions of each number.
4. Print the final similarity score.

---

## **Steps to Solve**

1. **Read the Input File**
    - Parse the file line by line.
    - Split each line into two integers and populate the left and right lists.

2. **Count Occurrences in the Right List**
    - Use a `Counter` from Python's `collections` module to count how many times each number appears in the right list.

3. **Calculate the Similarity Score**
    - For each number in the left list, multiply it by its count in the right list and add the result to the similarity score.

4. **Output the Result**
    - Print the total similarity score.

---

## **Pseudocode**

```plaintext
1. Open the input file and read all lines.
2. Initialize two empty lists: `left_list` and `right_list`.
3. For each line in the file:
    a. Split the line into two integers.
    b. Append the first integer to `left_list` and the second to `right_list`.
4. Use `Counter` to count occurrences of numbers in `right_list`.
5. Initialize `similarity_score` to 0.
6. For each number in `left_list`:
    a. Get its count in `right_list` using the counter.
    b. Multiply the number by its count and add the result to `similarity_score`.
7. Print the `similarity_score`.
```

---

## **Code Implementation**

```python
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
```

---

## **Explanation of the Code**

### **`read_input` Function**
- **Purpose**: Reads the input file and populates `left_list` and `right_list`.
- **Logic**:
  - Each line is split into two integers.
  - The first integer is added to `left_list`, and the second to `right_list`.

### **`calculate_similarity_score` Function**
- **Purpose**: Computes the similarity score.
- **Logic**:
  - Use `Counter` to count occurrences of each number in the right list.
  - For each number in the left list, multiply it by its count in the right list and add it to the score.

### **`main` Function**
- **Purpose**: Orchestrates the program flow.
- **Logic**:
  - Reads input from the file.
  - Calls `calculate_similarity_score` to compute the score.
  - Prints the final score.

---

## **Complexity Analysis**

1. **File Reading**: O(n), where `n` is the number of lines in the file.
2. **Counting Occurrences**: O(m), where `m` is the size of the `right_list`.
3. **Calculating the Score**: O(n), where `n` is the size of the `left_list`.

**Overall Time Complexity**: O(n + m)
**Space Complexity**: O(m) for storing the `Counter`.

---

## **Usage Instructions**

1. Save the input data into a file named `input.txt`.
2. Place the Python script in the same directory as `input.txt`.
3. Run the script using Python:

   ```bash
   python script_name.py
   ```

4. The program will print the similarity score to the console.

---

## **Example**

**Input File (`input.txt`)**:
```
3 4
4 3
2 5
1 3
3 9
3 3
```

**Output**:
```
Similarity Score: 31
```

