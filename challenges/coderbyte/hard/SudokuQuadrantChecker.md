# Sudoku Quadrant Checker

## Problem Statement

Have the function `SudokuQuadrantChecker(strArr)` read the `strArr` parameter being passed which will represent a 9x9 Sudoku board of integers ranging from 1 to 9. The rules of Sudoku are:

- Each of the 9 integers must appear in every row and column.
- Each 3x3 sub-grid should not have any integers repeating.

The input `strArr` will represent a Sudoku board, and it will be structured in the following format:

```
["[N,N,N,N,x,x,x,x,x]",
 "(x,x,x,x,x,x,x,x,x)",
 ...]
```

Where `N` stands for an integer between 1 and 9, and `x` represents an empty cell.

Your program will determine if the board is legal or not. The board does not necessarily have to be completed. If the board is legal, the program should return the string **"legal"**. If it is not legal, the program should return the 3x3 quadrants (separated by commas) where the errors exist. The 3x3 quadrants are numbered from 1 to 9, starting from the top-left quadrant going to the bottom-right quadrant.

### Example Inputs and Outputs

#### Example 1
- **Input:**

```
["[1,2,3,4,5,6,7,8,1]",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)"]
```
- **Output:** `1,3,4`

#### Example 2
- **Input:**

```
["[1,2,3,4,5,6,7,8,9]",
 "(x,x,x,x,x,x,x,x,x)",
 "(6,x,5,x,3,x,4,x,x)",
 "(2,x,1,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,x)",
 "(x,x,x,x,x,x,x,x,9)"]
```
- **Output:** `3,4,5,9`

---

## Code Implementation

```javascript
function SudokuQuadrantChecker(strArr) {
    // Convert the input string array to a 2D array of values
    const board = strArr.map(row => row.substr(1, row.length - 2).split(','));

    // Initialize an empty object to store quadrants with errors
    const errors = {};

    // Iterate through each row and column of the board
    for (let row = 0; row < board.length; row++) {
        for (let col = 0; col < board[row].length; col++) {
            // Ignore empty cells represented by 'x'
            if (board[row][col] === 'x') {
                continue;
            }

            // Calculate the current quadrant number
            let quadrant = Math.floor(row / 3) * 3 + Math.floor(col / 3) + 1;

            // Check for errors in the current row
            for (let i = 0; i < board.length; i++) {
                if (i !== col) { // Not testing itself
                    if (board[row][i] === board[row][col]) {
                        errors[quadrant] = 1;
                    }
                }
            }

            // Check for errors in the current column
            for (let i = 0; i < board[0].length; i++) {
                if (i !== row) { // Not testing itself
                    if (board[i][col] === board[row][col]) {
                        errors[quadrant] = 1;
                    }
                }
            }

            // Check for errors in the current 3x3 box
            for (let r = 0; r < 3; r++) {
                for (let c = 0; c < 3; c++) {
                    let rowQuadrant = Math.floor(row / 3);
                    let colQuadrant = Math.floor(col / 3);

                    if (
                        board[row][col] === 
                        board[rowQuadrant * 3 + r][colQuadrant * 3 + c]
                    ) {
                        if (
                            row !== rowQuadrant * 3 + r &&
                            col !== colQuadrant * 3 + c
                        ) {
                            errors[quadrant] = 1;
                        }
                    }
                }
            }
        }
    }

    // If there are no errors, return 'legal'
    if (Object.keys(errors).length === 0) {
        return 'legal';
    }

    // Otherwise, return the list of quadrants with errors, separated by commas
    return Object.keys(errors).join(',');
}

// keep this function call here
console.log(SudokuQuadrantChecker(readline()));
```

---

## Explanation of the Code

1. **Convert Input String to 2D Array**:
   ```javascript
   const board = strArr.map(row => row.substr(1, row.length - 2).split(','));
   ```
   Each row in `strArr` is converted to an array of elements by removing the enclosing brackets and splitting by commas. This creates a 2D representation of the Sudoku board.

2. **Initialize Errors Object**:
   ```javascript
   const errors = {};
   ```
   This object stores the quadrants (keys) where errors are found. Quadrant numbers will be marked as `1` if errors exist.

3. **Iterate Through the Board**:
   ```javascript
   for (let row = 0; row < board.length; row++) {
       for (let col = 0; col < board[row].length; col++) {
           if (board[row][col] === 'x') {
               continue;
           }
           let quadrant = Math.floor(row / 3) * 3 + Math.floor(col / 3) + 1;
           ...
       }
   }
   ```
   Nested loops iterate through each row and column of the board. Empty cells (`'x'`) are skipped.

4. **Calculate Quadrant Number**:
   ```javascript
   let quadrant = Math.floor(row / 3) * 3 + Math.floor(col / 3) + 1;
   ```
   This formula maps a cell to its corresponding 3x3 quadrant. Quadrants are numbered 1–9.

5. **Row and Column Error Checks**:
   - **Row Check**:
     ```javascript
     for (let i = 0; i < board.length; i++) {
         if (i !== col && board[row][i] === board[row][col]) {
             errors[quadrant] = 1;
         }
     }
     ```
     Rows are checked for duplicate numbers. If a duplicate is found, the corresponding quadrant is added to the `errors` object.

   - **Column Check**:
     ```javascript
     for (let i = 0; i < board[0].length; i++) {
         if (i !== row && board[i][col] === board[row][col]) {
             errors[quadrant] = 1;
         }
     }
     ```
     Columns are checked similarly for duplicate numbers, and errors are recorded in the `errors` object.

6. **3x3 Sub-grid Error Check**:
   ```javascript
   for (let r = 0; r < 3; r++) {
       for (let c = 0; c < 3; c++) {
           let rowQuadrant = Math.floor(row / 3);
           let colQuadrant = Math.floor(col / 3);
           if (
               board[row][col] === board[rowQuadrant * 3 + r][colQuadrant * 3 + c]
           ) {
               if (
                   row !== rowQuadrant * 3 + r &&
                   col !== colQuadrant * 3 + c
               ) {
                   errors[quadrant] = 1;
               }
           }
       }
   }
   ```
   A nested loop iterates through the cells of the current 3x3 sub-grid (quadrant). Compares the current cell with others in the same quadrant while ensuring it doesn't compare with itself.

7. **Return Result**:
   ```javascript
   if (Object.keys(errors).length === 0) {
       return 'legal';
   }
   return Object.keys(errors).join(',');
   ```
   If no errors are found, the board is valid, and `"legal"` is returned. Otherwise, the quadrants with errors are returned as a comma-separated string.

8. **Efficiency**:
   The code efficiently checks each rule of Sudoku by leveraging loops and indexing, minimizing redundant checks.

