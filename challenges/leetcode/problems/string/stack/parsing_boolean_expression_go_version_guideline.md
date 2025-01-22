# Parsing a Boolean Expression (LeetCode 1106)

## **Problem Statement**
A boolean expression evaluates to either `true` or `false` and can be in one of the following forms:
1. `'t'`: Evaluates to `true`.
2. `'f'`: Evaluates to `false`.
3. `'!(subExpr)'`: Evaluates to the logical NOT of the inner expression `subExpr`.
4. `'&(subExpr1, subExpr2, ..., subExprn)'`: Evaluates to the logical AND of the inner expressions where `n \u2265 1`.
5. `'|(subExpr1, subExpr2, ..., subExprn)'`: Evaluates to the logical OR of the inner expressions where `n \u2265 1`.

### **Task**
Given a string `expression` representing a boolean expression, return its evaluation result.

### **Constraints**
- \(1 \leq \text{expression.length} \leq 2 \times 10^4\)
- The expression contains only the following characters:
  - `'('`, `')'`, `'&'`, `'|'`, `'!'`, `'t'`, `'f'`, `','`.

### **Examples**
#### Example 1
Input:
```plaintext
expression = "&(|(f))"
```

Output:
```plaintext
false
```

**Explanation**:
1. Evaluate `|(f)` → `f`.
2. The expression becomes `&(f)` → `f`.
3. Final result: `false`.

---

#### Example 2
Input:
```plaintext
expression = "|(f,f,f,t)"
```

Output:
```plaintext
true
```

**Explanation**:
- The OR of `false, false, false, true` evaluates to `true`.

---

#### Example 3
Input:
```plaintext
expression = "!(&(f,t))"
```

Output:
```plaintext
true
```

**Explanation**:
1. Evaluate `&(f, t)` → `false`.
2. The expression becomes `!(f)` → `true`.
3. Final result: `true`.

---

# Instruction Steps

1. Parse the expression string character by character.
2. Use a stack-based approach to manage operators, parentheses, and boolean values.
3. Upon encountering `')'`, evaluate the sub-expression grouped by the nearest `'('` and its associated operator.
4. Return the final boolean value after parsing the entire expression.

---

# Pseudocode

```plaintext 
Initialize an empty stack to hold both operators and boolean values

For each character in the expression:
  - Ignore commas
  - If '(', '!', '&', or '|', push onto the stack
  - If 't', push true onto the stack
  - If 'f', push false onto the stack
  - If ')':
      - Collect boolean values from the stack until '(' is encountered
      - Pop the '(' and check for an operator above it in the stack
      - Apply the operator to the collected boolean values
      - Push the result back onto the stack

At the end, the top of the stack contains the final boolean result.
Return the result
```

---

# Wrong Code Implementation

```go
package stack

func parseBoolExpr(expression string) bool {
    stack := []rune{}
    stackBool := [][]bool{}

    for _, char := range expression {
        if char == ',' {
            continue
        } else if char == ')' {
            temp := stackBool[len(stackBool)-1]
            stackBool = stackBool[:len(stackBool)-1]

            op := stack[len(stack)-1]
            stack = stack[:len(stack)-1]

            var result bool
            switch op {
            case '!':
                result = !temp[0]
            case '&':
                result = true
                for _, val := range temp {
                    if !val {
                        result = false
                        break
                    }
                }
            case '|':
                result = false
                for _, val := range temp {
                    if val {
                        result = true
                        break
                    }
                }
            }

            if len(stackBool) > 0 {
                stackBool[len(stackBool)-1] = append(stackBool[len(stackBool)-1], result)
            } else {
                stackBool = append(stackBool, []bool{result})
            }
        } else if char == 't' || char == 'f' {
            val := char == 't'
            if len(stackBool) > 0 {
                stackBool[len(stackBool)-1] = append(stackBool[len(stackBool)-1], val)
            } else {
                stackBool = append(stackBool, []bool{val})
            }
        } else {
            stack = append(stack, char)
            if char == '!' || char == '&' || char == '|' {
                stackBool = append(stackBool, []bool{})
            }
        }
    }

    return stackBool[0][0]
}
```

---

# Correct Code Implementation

```go
package stack

func parseBoolExpr(expression string) bool {
    var s []interface{}

    for _, char := range expression {
        switch char {
        case ',':
            continue
        case '(', '!', '&', '|':
            s = append(s, char)
        case 't':
            s = append(s, true)
        case 'f':
            s = append(s, false)
        case ')':
            var subExprBools []bool
            for s[len(s)-1] != '(' {
                top := s[len(s)-1]
                s = s[:len(s)-1]
                subExprBools = append([]bool{top.(bool)}, subExprBools...)
            }
            s = s[:len(s)-1]

            if len(s) > 0 && (s[len(s)-1] == '!' || s[len(s)-1] == '&' || s[len(s)-1] == '|') {
                op := s[len(s)-1]
                s = s[:len(s)-1]
                var result bool
                if op == '!' {
                    result = !subExprBools[0]
                } else if op == '&' {
                    result = true
                    for _, b := range subExprBools {
                        if !b {
                            result = false
                            break
                        }
                    }
                } else if op == '|' {
                    result = false
                    for _, b := range subExprBools {
                        if b {
                            result = true
                            break
                        }
                    }
                }
                s = append(s, result)
            }
        }
    }

    return s[0].(bool)
}
```

### **Explanation of the Code**

1. **Stack Initialization**:
   - The `s` stack is used to process characters and intermediate results from the expression.

2. **Character Processing**:
   - **Operators (`!`, `&`, `|`) and Parentheses (`(`, `)`)**:
     - Push operators and parentheses onto the stack for later processing.
   - **Boolean Values (`t`, `f`)**:
     - Convert `'t'` to `true` and `'f'` to `false` and push them onto the stack.

3. **Closing Parenthesis Handling**:
   - When encountering `')'`:
     - Collect all boolean values between the last `'('`.
     - Determine the operator (`!`, `&`, `|`) from the stack.
     - Evaluate the sub-expression based on the operator:
       - **NOT (`!`)**: Negate the single boolean value.
       - **AND (`&`)**: Return `true` if all values are `true`; otherwise, `false`.
       - **OR (`|`)**: Return `true` if at least one value is `true`; otherwise, `false`.
     - Push the result back onto the stack.

4. **Final Result**:
   - After processing the entire expression, the result will be at the top of the stack.

### **Test Cases for Stack-Based Implementation**

#### Test Case 1: `"!(f)"`
Input:
```plaintext
!(f)
```
**Steps**:
1. Push `'!'`, `'('`, and `false` (`f`) onto the stack.
2. Encounter `')'`:
   - Pop `false`.
   - Negate: `!false = true`.
   - Push `true` back onto the stack.
3. Final result: `true`.

Output:
```plaintext
true
```

---

#### Test Case 2: `"&(t,f)"`
Input:
```plaintext
&(t,f)
```
**Steps**:
1. Push `'&'`, `'('`, `true` (`t`), and `false` (`f`) onto the stack.
2. Encounter `')'`:
   - Pop `false` and `true`.
   - Apply `&`: `true AND false = false`.
   - Push `false` back onto the stack.
3. Final result: `false`.

Output:
```plaintext
false
```

---

#### Test Case 3: `"|(f,t,f)"`
Input:
```plaintext
|(f,t,f)
```
**Steps**:
1. Push `'|'`, `'('`, `false` (`f`), `true` (`t`), and `false` (`f`) onto the stack.
2. Encounter `')'`:
   - Pop `false`, `true`, and `false`.
   - Apply `|`: `false OR true OR false = true`.
   - Push `true` back onto the stack.
3. Final result: `true`.

Output:
```plaintext
true
```

---

# The Changes and Difference to Make the Code Work and Pass All Test Cases

1. **Unified Stack:** Combined operators and boolean values into a single stack (`s`) to simplify management of sub-expressions.
2. **Proper Parentheses Handling:** Treated `'('` as a marker and ensured it was popped correctly before evaluating sub-expressions.
3. **Operator Application:** Ensured the correct operator (`'!'`, `'&'`, or `'|'`) was applied to the collected boolean values.
4. **Graceful Edge Case Handling:** Added checks to handle sub-expressions without operators (e.g., `(t)`).
5. **Simplified Boolean Processing:** Avoided unnecessary nested logic by directly pushing boolean values onto the stack.

---

# The Ideas Behind the Changes

1. **Stack-Based Parsing:** Leveraged the Last-In-First-Out (LIFO) nature of stacks to manage nested structures in the expression.
2. **Operator Precedence:** Ensured operators applied to their corresponding sub-expressions by pairing them with parentheses.
3. **Error-Free Evaluation:** Prevented invalid operations by ensuring parentheses were processed correctly before applying operators.

---

# Explain Each Part of the Code

1. **Stack Initialization:**
   ```go
   var s []interface{}
   ```
   - A unified stack to store operators, parentheses, and boolean values.

2. **Processing Characters:**
   ```go
   for _, char := range expression {
       switch char {
       case ',', '(', '!', '&', '|':
           s = append(s, char)
       case 't':
           s = append(s, true)
       case 'f':
           s = append(s, false)
       case ')':
           // Evaluate sub-expression
       }
   }
   ```
   - Handles each character based on its type (operator, parenthesis, or boolean value).

3. **Evaluating Sub-Expressions:**
   ```go
   for s[len(s)-1] != '(' {
       top := s[len(s)-1]
       s = s[:len(s)-1]
       subExprBools = append([]bool{top.(bool)}, subExprBools...)
   }
   ```
   - Pops all boolean values until `'('` is found.

4. **Applying Operators:**
   ```go
   if op == '!' {
       result = !subExprBools[0]
   } else if op == '&' {
       result = true
       for _, b := range subExprBools {
           if !b {
               result = false
               break
           }
       }
   } else if op == '|' {
       result = false
       for _, b := range subExprBools {
           if b {
               result = true
               break
           }
       }
   }
   ```
   - Evaluates the boolean values based on the operator.

---

# Code Complexity

1. **Time Complexity:**
   - **Parsing:** Each character is processed once: `O(n)`.
   - **Sub-Expression Evaluation:** Boolean values within each sub-expression are processed once: `O(k)` for each sub-expression.
   - **Overall:** `O(n)`.

2. **Space Complexity:**
   - Stack stores operators and boolean values: `O(n)`.

---

# Notes on Test Cases

- **Edge Cases:** Handles single-value expressions (`!(t)`) and nested structures (`!(&(f,t))`).
- **Benchmarks:** Stress-tested with large inputs to ensure efficiency.

---

####  Helper Function `splitSubExpressions`
This function ensures correct splitting of sub-expressions by:
- Using a **balance counter** to track parentheses depth.
- Splitting only at commas when `balance == 0` (not inside nested parentheses).

#### **Detailed Explanation of Variables in `splitSubExpressions`**
```python
def splitSubExpressions(expr: str) -> list:
    parts = []  # List to store each sub-expression after splitting
    balance = 0  # Tracks parentheses depth to handle nesting correctly
    current = []  # Temporarily holds characters of the current sub-expression

    for char in expr:
        if char == ',' and balance == 0:
            # When not inside parentheses, split at ','
            parts.append("".join(current))  # Add the current sub-expression to the list
            current = []  # Reset for the next sub-expression
        else:
            # Update balance when encountering '(' or ')'
            if char == "(":
                balance += 1
            elif char == ")":
                balance -= 1
            current.append(char)  # Add the character to the current sub-expression

    if current:
        parts.append("".join(current))  # Add the final sub-expression if it exists

    return parts
```

### **Roles of Variables**
- `parts`: Stores all the split sub-expressions as a list.
- `balance`: Tracks the nesting level of parentheses:
  - Incremented for `(`.
  - Decremented for `)`.
  - Ensures splitting only occurs at the topmost level.
- `current`: Temporarily collects characters for the current sub-expression.
  - Reset when a split occurs (i.e., at a comma `,` when `balance == 0`).

### **Test Cases for `splitSubExpressions`**
#### Test Case 1: `"t,f"`
Input:
```plaintext
"t,f"
```
Steps:
1. Process `'t'`: Append to `current` → `current = ['t']`.
2. Process `','`: `balance == 0`, so append `"t"` to `parts` → `parts = ['t']`; reset `current`.
3. Process `'f'`: Append to `current` → `current = ['f']`.
4. Finalize: Append `"f"` to `parts` → `parts = ['t', 'f']`.

Output:
```plaintext
['t', 'f']
```

#### Test Case 2: `"!(t),f"`
Input:
```plaintext
"!(t),f"
```
Steps:
1. Process `'!'`: Append to `current` → `current = ['!']`.
2. Process `'('`: Increment `balance` to 1; append to `current` → `current = ['!', '(']`.
3. Process `'t'`: Append to `current` → `current = ['!', '(', 't']`.
4. Process `')'`: Decrement `balance` to 0; append to `current` → `current = ['!', '(', 't', ')']`.
5. Process `','`: `balance == 0`, so append `"!(t)"` to `parts` → `parts = ['!(t)']`; reset `current`.
6. Process `'f'`: Append to `current` → `current = ['f']`.
7. Finalize: Append `"f"` to `parts` → `parts = ['!(t)', 'f']`.

Output:
```plaintext
['!(t)', 'f']
```

#### Test Case 3: `"t,!(f)"`
Input:
```plaintext
"t,!(f)"
```
Steps:
1. Process `'t'`: Append to `current` → `current = ['t']`.
2. Process `','`: `balance == 0`, so append `"t"` to `parts` → `parts = ['t']`; reset `current`.
3. Process `'!'`: Append to `current` → `current = ['!']`.
4. Process `'('`: Increment `balance` to 1; append to `current` → `current = ['!', '(']`.
5. Process `'f'`: Append to `current` → `current = ['!', '(', 'f']`.
6. Process `')'`: Decrement `balance` to 0; append to `current` → `current = ['!', '(', 'f', ')']`.
7. Finalize: Append `"!(f)"` to `parts` → `parts = ['t', '!(f)']`.

Output:
```plaintext
['t', '!(f)']
```

---

### **Complexity Analysis**
#### **Time Complexity**
1. Splitting expressions using `splitSubExpressions` involves traversing the string:
   - Let \(n\) be the length of the expression.
   - Splitting requires \(O(n)\) traversal.
2. Recursive evaluation processes each sub-expression:
   - For nested expressions, the function may call itself multiple times, but each character is processed only once.
3. Overall: \(O(n)\).

#### **Space Complexity**
- Recursive calls and string slicing require stack space proportional to the depth of nesting:
  - Let \(d\) be the maximum depth of nested parentheses.
  - Space complexity is \(O(d)\).

---

### **Step-by-Step Execution**
#### Input: `expression = "&( |(f,t), !(f) )"

1. **Initial Evaluation**:
   - Expression: `&( |(f,t), !(f) )`
   - Operator: `&`
   - Inner: `|(f,t),!(f)`

2. **Split Sub-Expressions**:
   - Input to `splitSubExpressions`: `|(f,t),!(f)`
   - Result: `['|(f,t)', '!(f)']`

3. **Recursive Evaluation**:
   - Evaluate `|(f,t)`:
     - Operator: `|`
     - Inner: `f,t`
     - Split: `['f', 't']`
     - Results: `[False, True]`
     - OR result: `True`.
   - Evaluate `!(f)`:
     - Operator: `!`
     - Inner: `f`
     - Result: `not False` → `True`.

4. **Final AND Evaluation**:
   - Sub-expressions: `[True, True]`
   - AND result: `True`.

Output: `True`.

---

### **Key Insights**
- Efficient handling of nested parentheses is crucial.
- Recursive evaluation simplifies operator handling.
- Slicing (`expr[2:-1]`) isolates inner expressions for recursive processing.

---

# Test Suite

```go
package stack

import (
	"testing"
)

func Test_parseBoolExpr(t *testing.T) {
	tests := []struct {
		name       string
		expression string
		want       bool
	}{
		{
			name:       "Case 1: !(f) => true",
			expression: "!(f)",
			want:       true,
		},
		{
			name:       "Case 2: |(f,f,f,t) => true",
			expression: "|(f,f,f,t)",
			want:       true,
		},
		{
			name:       "Case 3: &(|(f)) => false",
			expression: "&(|(f))",
			want:       false,
		},
		{
			name:       "Case 4: !(&(f,t)) => true",
			expression: "!(&(f,t))",
			want:       true,
		},
		{
			name:       "Case 5: &(t,t,t) => true",
			expression: "&(t,t,t)",
			want:       true,
		},
		{
			name:       "Case 6: |(f,f,f,f) => false",
			expression: "|(f,f,f,f)",
			want:       false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := parseBoolExpr(tt.expression); got != tt.want {
				t.Errorf("parseBoolExpr(%v) = %v, want %v", tt.expression, got, tt.want)
			}
		})
	}
}

func Benchmark_parseBoolExpr(b *testing.B) {
	largeInput := "!(&(|(t,t,t),|(f,f,f),!(|(t,f,t,t,f,f,f,f,t))))"
	for i := 0; i < 1000; i++ {
		largeInput += "|(t,f,t,f,t)"
	}

	for i := 0; i < b.N; i++ {
		_ = parseBoolExpr(largeInput)
	}
}
```

