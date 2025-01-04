import unittest
from max_height_cuboids import Solution

class TestMaxHeight(unittest.TestCase):
    def test_maxHeight(self):
        solution = Solution()

        test_cases = [
            {
                "name": "Case 1: Simple case",
                "cuboids": [
                    [50, 45, 20],
                    [95, 37, 53],
                    [45, 23, 12],
                ],
                "expected": 190,
            },
            {
                "name": "Case 2: Two cuboids",
                "cuboids": [
                    [38, 25, 45],
                    [76, 35, 3],
                ],
                "expected": 76,
            },
            {
                "name": "Case 3: Multiple similar cuboids",
                "cuboids": [
                    [7, 11, 17],
                    [7, 17, 11],
                    [11, 7, 17],
                    [11, 17, 7],
                    [17, 7, 11],
                    [17, 11, 7],
                ],
                "expected": 102,
            },
        ]

        for case in test_cases:
            with self.subTest(case=case["name"]):
                result = solution.maxHeight(case["cuboids"])
                self.assertEqual(result, case["expected"], f"{case['name']} failed.")

    def benchmark_maxHeight(self):
        import time
        solution = Solution()

        cuboids = [
            [7, 11, 17],
            [7, 17, 11],
            [11, 7, 17],
            [11, 17, 7],
            [17, 7, 11],
            [17, 11, 7],
        ]

        start_time = time.time()
        for _ in range(1000):  # Adjust the number of iterations for benchmarking
            solution.maxHeight(cuboids)
        duration = time.time() - start_time
        print(f"Benchmark completed in {duration:.6f} seconds.")

# Example usage
if __name__ == "__main__":
    unittest.main()

