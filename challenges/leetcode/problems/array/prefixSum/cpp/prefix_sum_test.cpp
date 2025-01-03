// +build ignore
#include <iostream>
#include <vector>
#include <numeric>
#include <gtest/gtest.h>

int WaysToSplitArray(const std::vector<int>& nums) {
    long long totalSum = std::accumulate(nums.begin(), nums.end(), 0LL);
    long long prefixSum = 0;
    int validSplits = 0;

    for (size_t i = 0; i < nums.size() - 1; ++i) {
        prefixSum += nums[i];
        long long rightSum = totalSum - prefixSum;
        if (prefixSum >= rightSum) {
            ++validSplits;
        }
    }

    return validSplits;
}

// Unit tests
TEST(WaysToSplitArrayTest, ExampleCases) {
    EXPECT_EQ(WaysToSplitArray({10, 4, -8, 7}), 2);
    EXPECT_EQ(WaysToSplitArray({2, 3, 1, 0}), 2);
}

TEST(WaysToSplitArrayTest, EdgeCases) {
    EXPECT_EQ(WaysToSplitArray({5}), 0);
    EXPECT_EQ(WaysToSplitArray({1, 2}), 0);
    EXPECT_EQ(WaysToSplitArray({-1, -2, -3, -4}), 2);
}

TEST(WaysToSplitArrayTest, LargeCases) {
    EXPECT_EQ(WaysToSplitArray({1, 1, 1, 1, 1, 1, 1, 1, 1, 1}), 5);
    EXPECT_EQ(WaysToSplitArray({10, -5, 2, 1, -1, 3, 4}), 5);
    EXPECT_EQ(WaysToSplitArray({1, -1, 1, -1, 1, -1}), 5);
}

// Benchmark test
void BenchmarkWaysToSplitArray() {
    std::vector<int> largeInput;
    for (int i = 1; i <= 100000; ++i) {
        largeInput.push_back(i);
    }

    int result = WaysToSplitArray(largeInput);
    std::cout << "Benchmark result: " << result << std::endl;
}

int main(int argc, char** argv) {
    ::testing::InitGoogleTest(&argc, argv);
    int testResult = RUN_ALL_TESTS();

    std::cout << "Running benchmark..." << std::endl;
    BenchmarkWaysToSplitArray();

    return testResult;
}

