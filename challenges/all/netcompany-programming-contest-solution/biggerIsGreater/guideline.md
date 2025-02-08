# **Guidelines for Solving "Bigger is Greater" Problem in Go**

## **Problem Statement**
Given a word, generate the smallest lexicographically greater permutation. If no such permutation exists, return "no answer".

### **Steps to Solve the Problem**

### **1. Understanding Lexicographical Order**
- Lexicographical order is akin to dictionary order.
- The goal is to generate the next permutation that is just greater than the given word.

### **2. Observations & Approach**
- If the string is entirely sorted in **descending order**, there is **no greater permutation** possible.
- Otherwise, we need to identify the **rightmost character** that can be swapped to make the word greater.

### **3. Algorithm Breakdown**
1. **Find Pivot**:
   - Traverse from **right to left** and find the first character that is **smaller** than its next character.
2. **Find the Smallest Greater Element**:
   - From the right, find the **smallest character** greater than the pivot.
3. **Swap the Characters**:
   - Swap these two characters.
4. **Reverse the Suffix**:
   - Reverse the portion after the pivot to ensure the next smallest permutation.

### **4. Implementation in Go**
```go
package main

import (
    "fmt"
    "strings"
)

// Function to find the next lexicographical permutation
func nextPermutation(word string) string {
    chars := []rune(word)
    n := len(chars)

    // Step 1: Find pivot (rightmost decreasing element)
    i := n - 2
    for i >= 0 && chars[i] >= chars[i+1] {
        i--
    }

    // If no pivot found, return "no answer"
    if i == -1 {
        return "no answer"
    }

    // Step 2: Find the smallest character larger than pivot on the right side
    j := n - 1
    for chars[j] <= chars[i] {
        j--
    }

    // Step 3: Swap the pivot with this character
    chars[i], chars[j] = chars[j], chars[i]

    // Step 4: Reverse the suffix to get the smallest permutation
    reverse(chars, i+1, n-1)

    return string(chars)
}

// Helper function to reverse a part of the rune slice
func reverse(chars []rune, left, right int) {
    for left < right {
        chars[left], chars[right] = chars[right], chars[left]
        left++
        right--
    }
}

func main() {
    testCases := []string{"ab", "bb", "hefg", "dhkc", "dkhc", "dcba"}
    for _, test := range testCases {
        fmt.Printf("%s -> %s\n", test, nextPermutation(test))
    }
}
```

### **5. Code Explanation**
- **Find the pivot:** We traverse the string **from right to left** to find the first decreasing character.
- **Find the smallest greater element:** We locate the smallest element larger than the pivot.
- **Swap elements:** Swap the pivot with the selected element.
- **Reverse the suffix:** Ensure the order is the next smallest possible permutation.

### **6. Test Cases & Expected Output**
| **Input** | **Output** |
|-----------|-----------|
| `ab`      | `ba`      |
| `bb`      | `no answer` |
| `hefg`    | `hegf`    |
| `dhkc`    | `dhck`    |
| `dkhc`    | `hcdk`    |
| `dcba`    | `no answer` |

### **7. Edge Cases Considered**
- Words already in **descending order** should return **"no answer"**.
- The smallest valid swap should be made.
- Single-letter words should return **"no answer"**.

### **8. Complexity Analysis**
- Finding the pivot: **O(n)**
- Finding the next larger character: **O(n)**
- Swapping and reversing: **O(n)**
- **Overall Complexity: O(n)**

This ensures that the solution efficiently finds the next lexicographical permutation in linear time.

