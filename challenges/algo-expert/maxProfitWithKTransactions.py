def maxProfitWithKTransactions(prices, k):
    if not len(prices):
        return 0
    
    evenProfits = [0 for _ in prices]
    oddProfits = [0 for _ in prices]
    
    for t in range(1, k + 1):
        maxThusFar = float('-inf')
        if t % 2 == 1:
            currentProfits = oddProfits
            previousProfits = evenProfits
        else:
            currentProfits = evenProfits
            previousProfits = oddProfits
        
        for d in range(1, len(prices)):
            maxThusFar = max(maxThusFar, previousProfits[d - 1] - prices[d - 1])
            currentProfits[d] = max(currentProfits[d - 1], maxThusFar + prices[d])
    
    return evenProfits[-1] if k % 2 == 0 else oddProfits[-1]

# Test cases based on the screenshots you provided
test_cases = [
    {"k": 2, "prices": [5, 11, 3, 50, 60, 90], "expected": 93},
    {"k": 1, "prices": [], "expected": 0},
    {"k": 1, "prices": [], "expected": 0},
    {"k": 1, "prices": [1, 10], "expected": 9},
    {"k": 3, "prices": [1, 10], "expected": 9},
]

def run_test_cases(test_cases, function_to_test):
    all_passed = True
    for i, test in enumerate(test_cases, 1):
        result = function_to_test(test["prices"], test["k"])
        if result == test["expected"]:
            print(f"Test Case {i} passed: Expected output {test['expected']} and got {result}")
        else:
            print(f"Test Case {i} failed: Expected output {test['expected']} but got {result}")
            all_passed = False
    if all_passed:
        print("All test cases passed!")
    else:
        print("Some test cases failed.")

# Run the test cases
run_test_cases(test_cases, maxProfitWithKTransactions)
