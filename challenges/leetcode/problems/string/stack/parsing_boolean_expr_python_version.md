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

## **Approach**

### **Pseudocode**
1. Define the main function `parseBoolExpr(expression)`:
   - It initializes a helper recursive function `evaluate`.
2. Inside `evaluate`:
   - Handle base cases: If the expression is `'t'`, return `True`; if `'f'`, return `False`.
   - Handle operators:
     - If the operator is `!`, extract the inner expression and return the negated result.
     - If the operator is `&`, split the inner sub-expressions and return `True` only if all sub-expressions evaluate to `True`.
     - If the operator is `|`, split the inner sub-expressions and return `True` if at least one sub-expression evaluates to `True`.
3. Implement a helper function `splitSubExpressions`:
   - Use a balance counter to split sub-expressions correctly even if nested parentheses exist.

---

### **Detailed Explanation of the Code**

#### **1. Main Function**
```python
def parseBoolExpr(expression: str) -> bool:
    return evaluate(expression)
```
- It calls the `evaluate` function to handle recursive processing.

---

#### **2. Helper Function `evaluate`**
This function performs the main evaluation:
1. **Base Cases**:
   - If `expr` is `'t'`, return `True`.
   - If `expr` is `'f'`, return `False`.

2. **Handling Operators**:
   - **Negation (`!`)**:
     - Extract the inner expression using `expr[2:-1]` (removes `!` and outer parentheses).
     - Recursively evaluate the inner expression and return its negation.

   - **AND (`&`)**:
     - Extract the inner expressions.
     - Split them using `splitSubExpressions`.
     - Recursively evaluate each sub-expression.
     - Return `True` if all sub-expressions are `True`.

   - **OR (`|`)**:
     - Similar to AND but return `True` if **any** sub-expression is `True`.

---

#### **3. Helper Function `splitSubExpressions`**
This function ensures correct splitting of sub-expressions by:
- Using a **balance counter** to track parentheses depth.
- Splitting only at commas when `balance == 0` (not inside nested parentheses).

---

### **Final Code**

```python
class Solution:
    def parseBoolExpr(self, expression: str) -> bool:
        def evaluate(expr: str) -> bool:
            if expr == 't':
                return True
            if expr == 'f':
                return False
            if expr[0] == '!':
                return not evaluate(expr[2:-1])  # Remove `!` and parentheses
            if expr[0] == '&':
                parts = splitSubExpressions(expr[2:-1])  # Extract and split inner expressions
                return all(evaluate(part) for part in parts)  # All sub-expressions must be True
            if expr[0] == '|':
                parts = splitSubExpressions(expr[2:-1])  # Extract and split inner expressions
                return any(evaluate(part) for part in parts)  # At least one sub-expression must be True
            return False

        def splitSubExpressions(expr: str) -> list:
            parts = []
            balance = 0
            current = []
            for char in expr:
                if char == ',' and balance == 0:
                    parts.append("".join(current))
                    current = []
                else:
                    if char == "(":
                        balance += 1
                    elif char == ")":
                        balance -= 1
                    current.append(char)
            if current:
                parts.append("".join(current))
            return parts

        return evaluate(expression)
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
#### Input: `expression = "&( |(f,t), !(f) )"`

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

