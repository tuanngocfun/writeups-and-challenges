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

## Code Implementation (Go)

```go
package main

type BrowserHistory struct {
	current      string
	backStack    []string
	forwardStack []string
}

func Constructor(homepage string) BrowserHistory {
	return BrowserHistory{
		current:      homepage,
		backStack:    []string{},
		forwardStack: []string{},
	}
}

func (bh *BrowserHistory) Visit(url string) {
	bh.backStack = append(bh.backStack, bh.current) // Push current page to back stack
	bh.forwardStack = []string{}                    // Clear forward stack
	bh.current = url                                // Update current page
}

func (bh *BrowserHistory) Back(steps int) string {
	for steps > 0 && len(bh.backStack) > 0 {
		bh.forwardStack = append(bh.forwardStack, bh.current) // Push current to forward stack
		bh.current = bh.backStack[len(bh.backStack)-1]        // Pop from back stack to current
		bh.backStack = bh.backStack[:len(bh.backStack)-1]     // Remove last element from back stack
		steps--
	}
	return bh.current
}

func (bh *BrowserHistory) Forward(steps int) string {
	for steps > 0 && len(bh.forwardStack) > 0 {
		bh.backStack = append(bh.backStack, bh.current)       // Push current to back stack
		bh.current = bh.forwardStack[len(bh.forwardStack)-1]  // Pop from forward stack to current
		bh.forwardStack = bh.forwardStack[:len(bh.forwardStack)-1] // Remove last element from forward stack
		steps--
	}
	return bh.current
}

func main() {
	// Example usage
	browserHistory := Constructor("leetcode.com")
	browserHistory.Visit("google.com")
	browserHistory.Visit("facebook.com")
	browserHistory.Visit("youtube.com")
	println(browserHistory.Back(1))    // "facebook.com"
	println(browserHistory.Back(1))    // "google.com"
	println(browserHistory.Forward(1)) // "facebook.com"
	browserHistory.Visit("linkedin.com")
	println(browserHistory.Forward(2)) // "linkedin.com"
	println(browserHistory.Back(2))    // "google.com"
	println(browserHistory.Back(7))    // "leetcode.com"
}
```

---

## Code Explanation

1. **Constructor**
   ```go
   func Constructor(homepage string) BrowserHistory {
       return BrowserHistory{
           current:      homepage,
           backStack:    []string{},
           forwardStack: []string{},
       }
   }
   ```
   - Initializes the `BrowserHistory` struct with the homepage.
   - Sets up empty stacks for back and forward history.

2. **Visit(url)**
   ```go
   func (bh *BrowserHistory) Visit(url string) {
       bh.backStack = append(bh.backStack, bh.current) // Push current page to back stack
       bh.forwardStack = []string{}                    // Clear forward stack
       bh.current = url                                // Update current page
   }
   ```
   - Adds the current page to the `backStack`.
   - Clears the `forwardStack`.
   - Updates the `current` page to the new URL.

3. **Back(steps)**
   ```go
   func (bh *BrowserHistory) Back(steps int) string {
       for steps > 0 && len(bh.backStack) > 0 {
           bh.forwardStack = append(bh.forwardStack, bh.current) // Push current to forward stack
           bh.current = bh.backStack[len(bh.backStack)-1]        // Pop from back stack to current
           bh.backStack = bh.backStack[:len(bh.backStack)-1]     // Remove last element from back stack
           steps--
       }
       return bh.current
   }
   ```
   - Moves back `steps` times or until the back stack is empty.
   - Transfers the `current` page to the forward stack and updates `current` to the previous page.

4. **Forward(steps)**
   ```go
   func (bh *BrowserHistory) Forward(steps int) string {
       for steps > 0 && len(bh.forwardStack) > 0 {
           bh.backStack = append(bh.backStack, bh.current)       // Push current to back stack
           bh.current = bh.forwardStack[len(bh.forwardStack)-1]  // Pop from forward stack to current
           bh.forwardStack = bh.forwardStack[:len(bh.forwardStack)-1] // Remove last element from forward stack
           steps--
       }
       return bh.current
   }
   ```
   - Moves forward `steps` times or until the forward stack is empty.
   - Transfers the `current` page to the back stack and updates `current` to the next page.

---

## Complexity

1. **Time Complexity**
   - **`Visit(url)`**: \(O(1)\) for appending to the back stack and clearing the forward stack.
   - **`Back(steps)`**: \(O(steps)\) for moving back up to `steps` times.
   - **`Forward(steps)`**: \(O(steps)\) for moving forward up to `steps` times.

2. **Space Complexity**
   - \(O(N)\), where \(N\) is the number of visited pages stored in the stacks.

---

