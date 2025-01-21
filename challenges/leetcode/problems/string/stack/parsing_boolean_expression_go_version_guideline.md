# Problem Statement

You are tasked with evaluating a boolean expression represented as a string using specific operators:
- `!` (NOT): Negates a single boolean value.
- `&` (AND): Performs logical AND across multiple boolean values.
- `|` (OR): Performs logical OR across multiple boolean values.

Parentheses group sub-expressions, and boolean values are represented as:
- `t`: True
- `f`: False

Your function must correctly parse and evaluate the boolean expression, handling nested operators and parentheses.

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

