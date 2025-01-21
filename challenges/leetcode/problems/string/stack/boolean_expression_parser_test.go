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

