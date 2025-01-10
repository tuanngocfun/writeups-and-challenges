package LinkedList

import (
	"testing"
)

func TestBrowserHistory(t *testing.T) {
    t.Run("Visit and back example", func(t *testing.T) {
        browserHistory := Constructor("leetcode.com")
        browserHistory.Visit("google.com")
        browserHistory.Visit("facebook.com")
        browserHistory.Visit("youtube.com")

        got := browserHistory.Back(1)
        want := "facebook.com"
        if got != want {
            t.Errorf("Back(1) = %s, want %s", got, want)
        }
    })

    t.Run("Forward after back example", func(t *testing.T) {
        browserHistory := Constructor("leetcode.com")
        browserHistory.Visit("google.com")
        browserHistory.Visit("facebook.com")
        browserHistory.Visit("youtube.com")
        browserHistory.Back(2)

        got := browserHistory.Forward(1)
        want := "facebook.com"
        if got != want {
            t.Errorf("Forward(1) = %s, want %s", got, want)
        }
    })

    t.Run("Visit after back clears forward history", func(t *testing.T) {
        browserHistory := Constructor("leetcode.com")
        browserHistory.Visit("google.com")
        browserHistory.Visit("facebook.com")
        browserHistory.Visit("youtube.com")
        browserHistory.Back(2)
        browserHistory.Visit("linkedin.com")

        got := browserHistory.Forward(1)
        want := "linkedin.com"
        if got != want {
            t.Errorf("Forward(1) = %s, want %s", got, want)
        }
    })
}


func BenchmarkBrowserHistory(b *testing.B) {
	// We will repeatedly visit pages, then move back and forward
	for i := 0; i < b.N; i++ {
		bh := Constructor("leetcode.com")
		// Suppose we do some standard navigations
		bh.Visit("google.com")
		bh.Visit("facebook.com")
		bh.Visit("youtube.com")
		bh.Back(2)
		bh.Forward(1)
		bh.Visit("linkedin.com")
		bh.Back(1)
		bh.Forward(1)
	}
}

