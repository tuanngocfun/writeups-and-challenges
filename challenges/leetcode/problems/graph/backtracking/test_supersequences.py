import sys
import os
import pytest

# Ensure the test script finds the solution file
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from supersequences import Solution  # Importing Solution class from solution.py

@pytest.mark.supersequences  # Group name for pytest logs
@pytest.mark.parametrize("words, expected", [
    # Basic test cases with simple letter swaps
    (['ab', 'ba'], [[1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                     [2,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]),
    (['aa', 'ac'], [[2,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]),
    (['aa', 'bb', 'cc'], [[2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]),
    
    # Cyclic dependencies in letter pairs
    (['pr', 'rq', 'qp'], [[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,2,0,0,0,0,0,0,0,0],
                           [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,1,0,0,0,0,0,0,0,0],
                           [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,1,1,0,0,0,0,0,0,0,0]]),
    
    # Complex dependencies in letter groups
    (['jq', 'iq', 'qj', 'qi', 'ij'], [[0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0]]),
    (['ie','zi','ez','oz','ce','eo','zo'], [[0,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,2]]),
    
    # Larger sets with multiple dependencies
    (['cj', 'jc', 'ni', 'kj', 'jn', 'pa', 'li', 'nc'], [[1,0,1,0,0,0,0,0,1,2,1,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0],
                                                         [1,0,2,0,0,0,0,0,1,1,1,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0]]),
    (['mg','mm','dq','ma','ez','ug','gm','go','qm','od','eu','dz','ga','du'], [[1,0,0,1,1,0,1,0,0,0,0,0,2,0,1,0,1,0,0,0,2,0,0,0,0,1],
                                                                               [1,0,0,1,1,0,1,0,0,0,0,0,2,0,2,0,1,0,0,0,1,0,0,0,0,1],
                                                                               [1,0,0,1,1,0,2,0,0,0,0,0,2,0,1,0,1,0,0,0,1,0,0,0,0,1],
                                                                               [1,0,0,2,1,0,1,0,0,0,0,0,2,0,1,0,1,0,0,0,1,0,0,0,0,1]]),
    
    # Stress test for large input size and performance
    (['iw','ks','bi','jd','xe','ky','yh','ys','wk','xw','kd','wi','se','hx','yi','wy','wd','bc','er','sc','xk','xj','kr','bh','ij','eb','kh','kw','ji','is','hk','hs','bd','jb','yr','ew','bj','xd','dk','sb','si','bx','di','yw','dx','rs','ie','cr','wx','rd','rb','br','ek','cs','kx','rc','dr','yx','ws','xs','dc','cb','wc','hd','ke','ix','hc','dj','sy','je','ch','ir','sx','de','rj','ec','rk','xh','by','hj','ki','xc'],
     [[0,1,2,1,2,0,0,1,1,2,2,0,0,0,0,0,0,2,2,0,0,0,2,2,1,0],
      [0,2,1,1,1,0,0,2,1,2,2,0,0,0,0,0,0,2,2,0,0,0,2,2,1,0],
      [0,2,1,2,1,0,0,2,1,2,2,0,0,0,0,0,0,2,2,0,0,0,2,1,1,0],
      [0,2,1,2,1,0,0,2,2,1,2,0,0,0,0,0,0,2,2,0,0,0,2,1,1,0],
      [0,2,2,1,1,0,0,1,1,2,2,0,0,0,0,0,0,2,2,0,0,0,2,2,1,0],
      [0,2,2,2,1,0,0,1,1,2,2,0,0,0,0,0,0,1,2,0,0,0,2,2,1,0],
      [0,2,2,2,1,0,0,2,1,2,2,0,0,0,0,0,0,1,2,0,0,0,2,1,1,0],
      [0,2,2,2,2,0,0,1,2,1,2,0,0,0,0,0,0,1,1,0,0,0,1,2,2,0]])
])
def test_supersequences(words, expected):
    solution = Solution()
    result = solution.supersequences(words)
    assert result == expected, f"Test failed for words={words}. Expected {expected}, but got {result}"

