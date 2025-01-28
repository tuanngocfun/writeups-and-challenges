package countmentions

import (
	"testing"
	"reflect"
	"strconv" 
)

func TestCountMentions(t *testing.T) {
	tests := []struct {
		name          string
		numberOfUsers int
		events        [][]string
		want          []int
	}{
		{
			name: "Case 1: Basic mentions",
			numberOfUsers: 2,
			events: [][]string{
				{"MESSAGE", "10", "id1 id0"},
				{"OFFLINE", "11", "0"},
				{"MESSAGE", "71", "HERE"},
			},
			want: []int{2, 2},
		},
		{
			name: "Case 2: ALL mentions",
			numberOfUsers: 2,
			events: [][]string{
				{"MESSAGE", "10", "id1 id0"},
				{"OFFLINE", "11", "0"},
				{"MESSAGE", "12", "ALL"},
			},
			want: []int{2, 2},
		},
		{
			name: "Case 3: HERE mentions",
			numberOfUsers: 2,
			events: [][]string{
				{"OFFLINE", "10", "0"},
				{"MESSAGE", "12", "HERE"},
			},
			want: []int{0, 1},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := CountMentions(tt.numberOfUsers, tt.events); !reflect.DeepEqual(got, tt.want) {
				t.Errorf("CountMentions() = %v, want %v", got, tt.want)
			}
		})
	}
}

func BenchmarkCountMentions(b *testing.B) {
	numberOfUsers := 100
	events := [][]string{}
	for i := 0; i < 1000; i++ {
		if i%2 == 0 {
			events = append(events, []string{"MESSAGE", strconv.Itoa(i), "ALL"})
		} else {
			events = append(events, []string{"OFFLINE", strconv.Itoa(i), strconv.Itoa(i % numberOfUsers)})
		}
	}

	for i := 0; i < b.N; i++ {
		_ = CountMentions(numberOfUsers, events)
	}
}

