package LinkedList

type BrowserHistory struct {
	current      string
	backStack    []string
	forwardStack []string
}

// Constructor initializes a new BrowserHistory with the given homepage.
func Constructor(homepage string) BrowserHistory {
	return BrowserHistory{
		current:      homepage,
		backStack:    []string{},
		forwardStack: []string{},
	}
}

// Visit navigates to the specified URL from the current page.
func (bh *BrowserHistory) Visit(url string) {
	// Push current page to back stack
	bh.backStack = append(bh.backStack, bh.current)
	// Clear forward stack because we're branching to a new path
	bh.forwardStack = []string{}
	// Update current page
	bh.current = url
}

// Back moves up to `steps` pages backward.
// Returns the new current URL after going back.
func (bh *BrowserHistory) Back(steps int) string {
	for steps > 0 && len(bh.backStack) > 0 {
		// Move current page to forward stack
		bh.forwardStack = append(bh.forwardStack, bh.current)
		// Pop from back stack to current
		bh.current = bh.backStack[len(bh.backStack)-1]
		bh.backStack = bh.backStack[:len(bh.backStack)-1]
		steps--
	}
	return bh.current
}

// Forward moves up to `steps` pages forward.
// Returns the new current URL after going forward.
func (bh *BrowserHistory) Forward(steps int) string {
	for steps > 0 && len(bh.forwardStack) > 0 {
		// Move current page to back stack
		bh.backStack = append(bh.backStack, bh.current)
		// Pop from forward stack to current
		bh.current = bh.forwardStack[len(bh.forwardStack)-1]
		bh.forwardStack = bh.forwardStack[:len(bh.forwardStack)-1]
		steps--
	}
	return bh.current
}

