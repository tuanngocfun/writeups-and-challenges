# README: Solving the Advent of Code Day 1 Problem

## Problem Statement
You are tasked with calculating the **total distance** between two lists of integers (left and right) provided in an input file. The process involves:

1. Sorting both lists in ascending order.
2. Pairing the corresponding elements from the two sorted lists.
3. Computing the absolute difference between each pair.
4. Summing up all the absolute differences to get the total distance.

For example, given the lists:
```
Left List:  [3, 4, 2, 1, 3, 3]
Right List: [4, 3, 5, 3, 9, 3]
```
After sorting, they become:
```
Sorted Left List:  [1, 2, 3, 3, 3, 4]
Sorted Right List: [3, 3, 3, 4, 5, 9]
```
The pairs are:
```
(1, 3), (2, 3), (3, 3), (3, 4), (3, 5), (4, 9)
```
The distances are:
```
2, 1, 0, 1, 2, 5
```
The total distance is:
```
2 + 1 + 0 + 1 + 2 + 5 = 11
```

Your task is to implement a program to calculate this total distance for much larger inputs.

---

## Problem Analysis
1. **Input**: A file `input.txt` containing pairs of integers separated by spaces, where each line represents one pair.
2. **Output**: The total distance between the two lists of integers.
3. **Constraints**:
   - Both lists must have the same number of elements.
   - Input values are integers.
4. **Key Observations**:
   - Sorting ensures we pair the smallest values with the smallest, minimizing the total distance.
   - Efficient sorting and iteration are critical for handling large inputs.

---

## Steps to Solve the Problem
1. **Read Input**: Parse the input file to extract two lists of integers.
2. **Sort Lists**: Sort both lists in ascending order.
3. **Calculate Distances**: Pair the elements of the sorted lists, compute the absolute difference for each pair, and sum them up.
4. **Output Result**: Print the total distance.

---

## Pseudo Code
```
function calculate_total_distance(file):
    left_list, right_list = read_input(file)
    sort(left_list)
    sort(right_list)
    total_distance = 0
    for i from 0 to length(left_list):
        total_distance += abs(left_list[i] - right_list[i])
    return total_distance

function read_input(file):
    open file
    initialize left_list and right_list
    for each line in file:
        parse line into two integers
        append first integer to left_list
        append second integer to right_list
    return left_list, right_list
```

---

## Code Implementation
```go
package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"sort"
	"strconv"
	"strings"
)

// Function to calculate the total distance
func calculateTotalDistance(leftList, rightList []int) int {
	// Sort both lists
	sort.Ints(leftList)
	sort.Ints(rightList)

	// Calculate the total distance
	totalDistance := 0
	for i := 0; i < len(leftList); i++ {
		totalDistance += int(math.Abs(float64(leftList[i] - rightList[i])))
	}

	return totalDistance
}

// Helper function to read and parse the input from a file
func parseInputFromFile(filename string) ([]int, []int, error) {
	file, err := os.Open(filename)
	if err != nil {
		return nil, nil, err
	}
	defer file.Close()

	leftList := []int{}
	rightList := []int{}

	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		line := scanner.Text()
		if line == "" {
			continue
		}
		parts := strings.Fields(line)
		if len(parts) != 2 {
			return nil, nil, fmt.Errorf("invalid line format: %s", line)
		}
		left, err1 := strconv.Atoi(parts[0])
		right, err2 := strconv.Atoi(parts[1])
		if err1 != nil || err2 != nil {
			return nil, nil, fmt.Errorf("invalid number format in line: %s", line)
		}
		leftList = append(leftList, left)
		rightList = append(rightList, right)
	}

	if err := scanner.Err(); err != nil {
		return nil, nil, err
	}

	return leftList, rightList, nil
}

func main() {
	// Input file
	filename := "input.txt"

	// Parse the input from the file
	leftList, rightList, err := parseInputFromFile(filename)
	if err != nil {
		fmt.Printf("Error reading input: %v\n", err)
		return
	}

	// Calculate the total distance
	result := calculateTotalDistance(leftList, rightList)
	fmt.Printf("Total Distance: %d\n", result)
}
```

---

## Explanation of Each Part of the Code
1. **Imports**:
   - `bufio`, `os`: For file reading.
   - `math`: For calculating absolute differences.
   - `sort`: For sorting the lists.
   - `strconv`: For converting strings to integers.
   - `strings`: For splitting lines into parts.
2. **`calculateTotalDistance` Function**:
   - Sorts the two lists.
   - Iterates through both lists, computing the absolute difference for each pair and adding it to the total distance.
3. **`parseInputFromFile` Function**:
   - Reads the file line by line.
   - Splits each line into two integers and appends them to the respective lists.
   - Handles errors like invalid file format or missing data.
4. **`main` Function**:
   - Reads input from `input.txt`.
   - Calls the parsing and calculation functions.
   - Prints the final total distance.

---

## Code Complexity
1. **Time Complexity**:
   - Sorting the lists: `O(n log n)`.
   - Calculating distances: `O(n)`.
   - Overall: `O(n log n)`.
2. **Space Complexity**:
   - Storing two lists of size `n`: `O(n)`.
   - Total: `O(n)`.

---

## How to Run
1. Ensure Go is installed.
2. Save the input in `input.txt`.
3. Save the program in `main.go`.
4. Run the program:
   ```bash
   go run main.go
   ```
5. The output will display the total distance. For example:
   ```bash
   Total Distance: 2086478
   ```


