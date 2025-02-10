package NumberTheory

/**
 * Assigns elements to groups based on divisibility constraints.
 * 
 * Approach:
 * 1. Build a map that stores the smallest index of each unique element.
 * 2. Iterate through each group and find the smallest indexed element that divides the group.
 * 3. Use a divisor iteration approach (loop up to sqrt(group)) to efficiently find the best matching element.
 * 4. Return an array containing the assigned element index or -1 if no valid element exists.
 */

func assignElements(groups []int, elements []int) []int {
    // Step 1: Create a map to store the smallest index of each unique element
    divisorMap := make(map[int]int)
    for idx, num := range elements {
        if _, exists := divisorMap[num]; !exists {
            divisorMap[num] = idx // Store the smallest index
        }
    }

    // Step 2: Assign elements to groups based on divisibility conditions
    result := make([]int, len(groups))
    for i, g := range groups {
        assignedIdx := -1
        
        // Step 3: Iterate over divisors of g to find the smallest indexed element
        for d := 1; d*d <= g; d++ {
            if g%d == 0 {
                // Check both divisors: d and g/d
                if idx, exists := divisorMap[d]; exists {
                    if assignedIdx == -1 || idx < assignedIdx {
                        assignedIdx = idx
                    }
                }
                if d != g/d { // Avoid duplicate divisor when g is a perfect square
                    if idx, exists := divisorMap[g/d]; exists {
                        if assignedIdx == -1 || idx < assignedIdx {
                            assignedIdx = idx
                        }
                    }
                }
            }
        }
        result[i] = assignedIdx
    }
    return result
}

