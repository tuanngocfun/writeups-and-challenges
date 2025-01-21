package stack

func parseBoolExpr(expression string) bool {
    // We store both runes (for operators/parentheses) and bools in the same stack
    var s []interface{}

    for _, char := range expression {
        switch char {
        case ',':
            // Ignore commas
            continue

        case '(', '!', '&', '|':
            // Push these directly onto the stack
            s = append(s, char)

        case 't':
            // Push boolean true
            s = append(s, true)

        case 'f':
            // Push boolean false
            s = append(s, false)

        case ')':
            // Pop all items until we find '('
            var subExprBools []bool
            // Keep popping until '('
            for s[len(s)-1] != '(' {
                top := s[len(s)-1]
                s = s[:len(s)-1]
                // top must be a boolean if it isn't '('
                subExprBools = append([]bool{top.(bool)}, subExprBools...)
            }
            // Pop the '('
            s = s[:len(s)-1]

            // Check if there's an operator on top of the stack
            // e.g., !, & or |
            var result bool
            if len(s) > 0 {
                switch s[len(s)-1] {
                case '!':
                    // Pop the operator
                    s = s[:len(s)-1]
                    // '!' applies to exactly one boolean in these expressions
                    // LeetCode format: "!(...)"
                    result = !subExprBools[0]

                case '&':
                    s = s[:len(s)-1]
                    result = true
                    for _, b := range subExprBools {
                        if !b {
                            result = false
                            break
                        }
                    }

                case '|':
                    s = s[:len(s)-1]
                    result = false
                    for _, b := range subExprBools {
                        if b {
                            result = true
                            break
                        }
                    }

                default:
                    // No operator, subExprBools was just wrapped in parentheses
                    // If there is no operator, it means something like "(t)" — just one subexpr
                    // so combine them by OR or AND? Actually in the "Parse Bool Expr" problem
                    // there's always an operator outside parentheses, but let's handle the case gracefully
                    if len(subExprBools) == 1 {
                        result = subExprBools[0]
                    } else {
                        // Or decide how to handle multiple booleans with no operator if it occurs
                        // For safety, let's do an AND:
                        result = true
                        for _, b := range subExprBools {
                            result = result && b
                        }
                    }
                }
            } else {
                // Edge case: no operator in the stack => just use the single subExprBools
                if len(subExprBools) == 1 {
                    result = subExprBools[0]
                } else {
                    // If there's more than one bool but no operator, interpret as needed
                    result = true
                    for _, b := range subExprBools {
                        result = result && b
                    }
                }
            }

            // Push the result of evaluating this sub-expression
            s = append(s, result)
        }
        // end switch
    }

    // Finally, the stack's top is our result
    // For well-formed expressions, it should be the only item on the stack
    return s[0].(bool)
}

