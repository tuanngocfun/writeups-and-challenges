# 1472. Design Browser History

## Problem Statement

You have a **single-tab** browser that starts with a **homepage**. The browser supports the following operations:

1. **`BrowserHistory(string homepage)`**  
   Initializes the object with the homepage of the browser.

2. **`void visit(string url)`**  
   Visits `url` from the current page.  
   *Effect:*
   - Clears all the forward history because we have branched to a new path in history.
   - Sets the current page to the newly visited URL.

3. **`string back(int steps)`**  
   Moves up to `steps` steps backward in the history.  
   *Effect:*
   - If `steps` is more than the available pages in the back history, move back only as many steps as possible.
   - Returns the new current URL.

4. **`string forward(int steps)`**  
   Moves up to `steps` steps forward in the history.  
   *Effect:*
   - If `steps` is more than the available pages in the forward history, move forward only as many steps as possible.
   - Returns the new current URL.

### Example

**Input**  
```
["BrowserHistory","visit","visit","visit","back","back","forward","visit","forward","back","back"]
[["leetcode.com"],["google.com"],["facebook.com"],["youtube.com"],[1],[1],[1],["linkedin.com"],[2],[2],[7]]
```
**Output**  
```
[null,null,null,null,"facebook.com","google.com","facebook.com",null,"linkedin.com","google.com","leetcode.com"]
```

**Explanation**  
```plaintext
BrowserHistory browserHistory = new BrowserHistory("leetcode.com");
browserHistory.visit("google.com");       // You are in "leetcode.com". 
                                          // Visit "google.com"
browserHistory.visit("facebook.com");     // You are in "google.com". 
                                          // Visit "facebook.com"
browserHistory.visit("youtube.com");      // You are in "facebook.com". 
                                          // Visit "youtube.com"
browserHistory.back(1);                   // Move back 1 step to "facebook.com"
browserHistory.back(1);                   // Move back 1 step to "google.com"
browserHistory.forward(1);                // Move forward 1 step to "facebook.com"
browserHistory.visit("linkedin.com");     // Visit "linkedin.com", 
                                          // clear forward history
browserHistory.forward(2);                // Forward 2 steps -> cannot move forward 
                                          // (no forward history)
browserHistory.back(2);                   // Move back 2 steps -> returns "google.com"
browserHistory.back(7);                   // Move back 7 steps -> returns "leetcode.com"
```

### Constraints

- 1 <= homepage.length <= 20
- 1 <= url.length <= 20
- 1 <= steps <= 100
- `homepage` and `url` consist of '.' or lower case English letters.
- At most 5000 calls will be made to `visit`, `back`, and `forward`.

---

## Approach

We can maintain **two stacks** to simulate the browsing history:

1. **back stack**: Pages we can go back to.
2. **forward stack**: Pages we can go forward to.
3. **current page**: Stores the current URL.

Whenever we:
- **Visit** a new URL:
  - Push the current page onto the **back** stack.
  - Clear the **forward** stack.
  - Set the **current page** to the new URL.

- **Back(steps)**:
  - Up to `steps` times, pop the top URL from the **back** stack and push the old current page onto the **forward** stack.
  - Update the **current page** to the popped value.
  - If the **back** stack is empty, stop.

- **Forward(steps)**:
  - Up to `steps` times, pop the top URL from the **forward** stack and push the old current page onto the **back** stack.
  - Update the **current page** to the popped value.
  - If the **forward** stack is empty, stop.

### Visual Diagram (Using Canvas)

```plaintext
 -------------------------------------------------------
|                  BROWSER HISTORY DESIGN              |
 -------------------------------------------------------
  
   +------------+       +-----------+       +-------------+
   | back stack |  ---> | current   |  ---> | forward     |
   |            |       | (url)     |       | stack       |
   +------------+       +-----------+       +-------------+
   
   Operations:
   - VISIT:
     * push(current) -> back_stack
     * current = new_url
     * forward_stack.clear()
     
   - BACK(k):
     for up to k times:
       * if back_stack NOT empty:
            forward_stack.push(current)
            current = back_stack.pop()
       else:
            break
       
   - FORWARD(k):
     for up to k times:
       * if forward_stack NOT empty:
            back_stack.push(current)
            current = forward_stack.pop()
       else:
            break
```

---

## Code Implementation (Python)

```python
class BrowserHistory:
    def __init__(self, homepage: str):
        """
        Initializes the browser history with the given homepage.
        """
        self.current = homepage         # current page
        self.back_stack = []           # stack to store pages for going back
        self.forward_stack = []        # stack to store pages for going forward

    def visit(self, url: str) -> None:
        """
        Navigates to a new URL from the current page.
        Clears all forward history and updates the current page to the new URL.
        """
        # Push current page onto back stack
        self.back_stack.append(self.current)
        # Clear forward stack when visiting a new URL
        self.forward_stack.clear()
        # Update current page
        self.current = url

    def back(self, steps: int) -> str:
        """
        Moves up to 'steps' steps back in history.
        Returns the current page after moving back.
        """
        for _ in range(steps):
            # If there is no page in the back stack, stop
            if not self.back_stack:
                break
            # Move current page to forward stack
            self.forward_stack.append(self.current)
            # Pop the page from back stack to become the current
            self.current = self.back_stack.pop()
        
        return self.current

    def forward(self, steps: int) -> str:
        """
        Moves up to 'steps' steps forward in history.
        Returns the current page after moving forward.
        """
        for _ in range(steps):
            # If there is no page in the forward stack, stop
            if not self.forward_stack:
                break
            # Move current page to back stack
            self.back_stack.append(self.current)
            # Pop the page from the forward stack to become the current
            self.current = self.forward_stack.pop()
        
        return self.current
```

---

## Code Explanation

1. **Constructor**  
   ```python
   def __init__(self, homepage: str):
       self.current = homepage
       self.back_stack = []
       self.forward_stack = []
   ```
   - `current` holds the currently displayed URL.
   - `back_stack` is a list of URLs we can move back to.
   - `forward_stack` is a list of URLs we can move forward to.

2. **visit(url)**  
   ```python
   def visit(self, url: str) -> None:
       self.back_stack.append(self.current)
       self.forward_stack.clear()
       self.current = url
   ```
   - Push the current page onto the `back_stack`.
   - Clearing `forward_stack` ensures all forward history is lost once we visit a new page.
   - Update the current page to the new `url`.

3. **back(steps)**  
   ```python
   def back(self, steps: int) -> str:
       for _ in range(steps):
           if not self.back_stack:
               break
           self.forward_stack.append(self.current)
           self.current = self.back_stack.pop()
       return self.current
   ```
   - For each step (up to `steps`), if there is at least one page in `back_stack`, do the following:
     1. Move `current` into `forward_stack`.
     2. Set `current` to the top of `back_stack`.
     3. Pop it from `back_stack`.
   - If `back_stack` becomes empty, we stop.

4. **forward(steps)**  
   ```python
   def forward(self, steps: int) -> str:
       for _ in range(steps):
           if not self.forward_stack:
               break
           self.back_stack.append(self.current)
           self.current = self.forward_stack.pop()
       return self.current
   ```
   - For each step (up to `steps`), if there is at least one page in `forward_stack`, do the following:
     1. Move `current` into `back_stack`.
     2. Set `current` to the top of `forward_stack`.
     3. Pop it from `forward_stack`.
   - If `forward_stack` is empty, we stop.

---

## Complexity

1. **Time Complexity**  
   - **`visit(url)`**: \(O(1)\) amortized.  
   - **`back(steps)`**: \(O(\text{steps})\) in the worst case.  
   - **`forward(steps)`**: \(O(\text{steps})\) in the worst case.  

2. **Space Complexity**  
   - We use two stacks that hold some subset of all visited pages. In the worst case, each call to `visit` might add one new entry. So total space used is \(O(N)\), where \(N\) is the number of visited pages.

Given the constraints (up to 5000 calls, each with up to 100 steps), this is efficient enough to pass all test cases comfortably.

---

## Example Walkthrough

**Given Test**  
```
["BrowserHistory","visit","visit","visit","back","back","forward","visit","forward","back","back"]
[["leetcode.com"],["google.com"],["facebook.com"],["youtube.com"],[1],[1],[1],["linkedin.com"],[2],[2],[7]]
```
1. **Initialize**  
   - `current = "leetcode.com"`
   - `back_stack = []`, `forward_stack = []`

2. **visit("google.com")**  
   - `back_stack = ["leetcode.com"]`
   - `current = "google.com"`
   - `forward_stack = []`

3. **visit("facebook.com")**  
   - `back_stack = ["leetcode.com", "google.com"]`
   - `current = "facebook.com"`
   - `forward_stack = []`

4. **visit("youtube.com")**  
   - `back_stack = ["leetcode.com", "google.com", "facebook.com"]`
   - `current = "youtube.com"`
   - `forward_stack = []`

5. **back(1)**  
   - Move one step back:
     - `forward_stack = ["youtube.com"]`
     - `current = "facebook.com"`
     - `back_stack = ["leetcode.com", "google.com"]`
   - Output: `"facebook.com"`

6. **back(1)**  
   - Move one step back:
     - `forward_stack = ["youtube.com", "facebook.com"]`
     - `current = "google.com"`
     - `back_stack = ["leetcode.com"]`
   - Output: `"google.com"`

7. **forward(1)**  
   - Move one step forward:
     - `back_stack = ["leetcode.com", "google.com"]`
     - `current = "facebook.com"`
     - `forward_stack = ["youtube.com"]`
   - Output: `"facebook.com"`

8. **visit("linkedin.com")**  
   - `back_stack = ["leetcode.com", "google.com", "facebook.com"]`
   - `current = "linkedin.com"`
   - `forward_stack = []` (cleared)

9. **forward(2)**  
   - `forward_stack` is empty, so `current` remains `"linkedin.com"`.
   - Output: `"linkedin.com"`

10. **back(2)**  
    - 1st back:
      - `forward_stack = ["linkedin.com"]`
      - `current = "facebook.com"`
      - `back_stack = ["leetcode.com", "google.com"]`
    - 2nd back:
      - `forward_stack = ["linkedin.com", "facebook.com"]`
      - `current = "google.com"`
      - `back_stack = ["leetcode.com"]`
    - Output: `"google.com"`

11. **back(7)**  
    - Only 1 back page available:
      - `forward_stack = ["linkedin.com", "facebook.com", "google.com"]`
      - `current = "leetcode.com"`
      - `back_stack = []`
    - Output: `"leetcode.com"`

Hence, the final outputs match the expectation.

---

