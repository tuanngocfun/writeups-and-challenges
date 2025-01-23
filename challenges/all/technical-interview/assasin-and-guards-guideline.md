## Problem Statement
You are given an `m x n` grid represented by a 2D array, where:

- `'A'` denotes the starting position of the assassin.
- `'X'` represents obstacles.
- `'>'`, `'<'`, `'^'`, and `'v'` represent guards facing right, left, up, and down, respectively.
- `'.'` denotes empty cells.

The guards can "see" all cells in a straight line in the direction they are facing until they encounter an obstacle, another guard, or the edge of the grid. The assassin's goal is to safely reach the bottom-right corner of the grid without stepping into any guard's line of sight or colliding with obstacles.

Write a function to determine if the assassin can safely reach the target.

---

## Problem Analysis

### Key Elements:
1. **Grid Layout:** Represents the game environment with obstacles, guards, and the assassin.
2. **Guard Behavior:** Guards monitor specific cells in their respective directions.
3. **Assassin Movement:** Assassin moves up, down, left, or right.
4. **Pathfinding:** The problem involves determining if a safe path exists for the assassin.

### Constraints:
- Guards can only see in straight lines in their specified directions.
- Obstacles and the grid's edges block guards' line of sight.
- The assassin cannot step into a guard's line of sight or an obstacle.

### Output:
The function should return `True` if a safe path exists and `False` otherwise.

---

## Step-by-Step Instructions to Solve

1. **Model the Problem:** Represent the grid as a 2D array where each cell indicates a type of terrain, obstacle, guard, or the assassin.
2. **Mark Guard's Line of Sight:** Traverse the grid to identify guards and mark all cells in their line of sight as unsafe.
3. **Pathfinding with BFS:** Implement Breadth-First Search (BFS) to find a path from the assassin's starting position to the bottom-right corner. Avoid cells marked as unsafe or containing obstacles.
4. **Output the Result:** If a path exists, return `True`; otherwise, return `False`.

---

## Pseudocode

```plaintext
function is_safe_path_possible(grid):
    rows ← length of grid
    cols ← length of grid[0]

    # Step 1: Mark all cells visible to guards
    mark_guard_line_of_sight(grid, rows, cols)

    # Step 2: Find the starting position of the assassin
    assassin_start ← find 'A' in grid

    if not assassin_start:
        return False

    # Step 3: Perform BFS to find a safe path
    queue ← deque([assassin_start])
    visited_cells ← set(assassin_start)

    while queue is not empty:
        current_position ← queue.pop()

        if current_position is bottom-right corner:
            return True

        for each direction in [up, down, left, right]:
            next_position ← move(current_position, direction)

            if next_position is valid and not visited and grid[next_position] is safe:
                add next_position to queue
                mark next_position as visited

    return False
```

---

## Code Implementation

```python
from collections import deque

def mark_guard_line_of_sight(grid, rows, cols):
    """
    Marks all cells visible to guards with '*', indicating unsafe zones.
    """
    direction_map = {'>': (0, 1), '<': (0, -1), '^': (-1, 0), 'v': (1, 0)}
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] in direction_map:
                delta_row, delta_col = direction_map[grid[row][col]]
                current_row, current_col = row + delta_row, col + delta_col
                while 0 <= current_row < rows and 0 <= current_col < cols and grid[current_row][current_col] == '.':
                    grid[current_row][current_col] = '*'
                    current_row += delta_row
                    current_col += delta_col

def is_safe_path_possible(grid):
    """
    Determines if the Assassin ('A') can safely reach the bottom-right corner of the grid.
    """
    rows, cols = len(grid), len(grid[0])

    # Step 1: Mark all cells visible to guards as unsafe
    mark_guard_line_of_sight(grid, rows, cols)
    
    # Step 2: Find the starting position of the Assassin
    assassin_start = None
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 'A':
                assassin_start = (row, col)
                break
        if assassin_start:
            break
    
    if not assassin_start:
        return False

    # Step 3: Perform Breadth-First Search (BFS) to find a path
    queue = deque([assassin_start])
    visited_cells = set([assassin_start])
    
    while queue:
        current_row, current_col = queue.popleft()
        
        # Check if we've reached the bottom-right corner
        if (current_row, current_col) == (rows - 1, cols - 1):
            return True
        
        # Explore adjacent cells
        for delta_row, delta_col in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            next_row, next_col = current_row + delta_row, current_col + delta_col
            if 0 <= next_row < rows and 0 <= next_col < cols and (next_row, next_col) not in visited_cells:
                if grid[next_row][next_col] == '.':
                    visited_cells.add((next_row, next_col))
                    queue.append((next_row, next_col))
    
    return False

# Example usage:
grid = [
    ['A', '.', '.', '.', '.'],
    ['.', '>', '.', 'X', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', 'X', '.', '<', '.'],
    ['.', '.', '.', '.', '.']
]

print(is_safe_path_possible(grid))  # Output: False
```

---

## Explanation of Each Part of the Code

1. **`mark_guard_line_of_sight` Function:**
   - This function identifies all guards on the grid and marks all cells visible to them as unsafe (`'*'`).
   - The `direction_map` dictionary specifies the direction each guard is facing.

2. **`is_safe_path_possible` Function:**
   - Finds the starting position of the Assassin (`'A'`).
   - Uses Breadth-First Search (BFS) to explore all possible paths from the starting position to the bottom-right corner.
   - Avoids cells that are unsafe (`'*'`) or obstacles (`'X'`).

3. **BFS Implementation:**
   - A queue is used to manage the Assassin's movement.
   - A set (`visited_cells`) tracks visited cells to avoid revisiting them.

---

## Code Complexity

1. **Time Complexity:**
   - Marking the guards' line of sight: \(O(m × n)\) (each cell is checked at most once).
   - BFS traversal: \(O(m × n)\) (each cell is visited at most once).
   - Total: \(O(m × n)\).

2. **Space Complexity:**
   - Space for the queue and visited set: \(O(m × n)\).
   - Total: \(O(m × n)\).

---


