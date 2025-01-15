# Serialization and Deserialization of a Binary Tree

Serialization is the process of converting a binary tree into a linear format that can be stored or transmitted, such as a string. Deserialization is the reverse process of reconstructing the binary tree from this linear format. 

Correct implementation ensures the original tree structure and data are accurately preserved.

## Why Serialization and Deserialization?
Serialization and deserialization are widely used in:
- **Storing Trees**: Saving binary trees compactly.
- **Transmitting Trees**: Sending tree data across networks.
- **Testing Equivalence**: Ensuring trees are equivalent after transformations.

### Common Approaches

#### 1. **Preorder Traversal**
- **Serialization**:
  - Traverses nodes in `root-left-right` order.
  - Marks `None` (null) nodes explicitly (e.g., with `#`).
- **Deserialization**:
  - Recursively reconstructs the tree using the preorder property where the root is processed first, followed by left and right subtrees.

#### Example
**Tree:**
```
      1
     / \
    2   3
       / \
      4   5
```
**Serialized (Preorder):**
```
"1,2,#,#,3,4,#,#,5,#,#"
```
**Deserialized Tree Graph:**
```
      1
     / \
    2   3
       / \
      4   5
```

#### 2. **Level-Order Traversal**
- **Serialization**:
  - Traverses nodes level by level using Breadth-First Search (BFS).
  - Marks `None` (null) nodes explicitly (e.g., with `#`).
  - Removes trailing `#` for compactness.
- **Deserialization**:
  - Iteratively reconstructs the tree using BFS properties.

#### Example
**Tree:**
```
      1
     / \
    2   3
       / \
      4   5
```
**Serialized (Level-Order):**
```
"1,2,3,#,#,4,5"
```
**Deserialized Tree Graph:**
```
      1
     / \
    2   3
       / \
      4   5
```

## Python Implementations

### Preorder Traversal Implementation
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class PreorderCodec:
    def serialize(self, root):
        def helper(node):
            if not node:
                return "#"
            return f"{node.val},{helper(node.left)},{helper(node.right)}"
        return helper(root)

    def deserialize(self, data):
        if not data:
            return None
            
        def helper(nodes):
            val = next(nodes)
            if val == "#":
                return None
            node = TreeNode(int(val))
            node.left = helper(nodes)
            node.right = helper(nodes)
            return node
        
        nodes = iter(data.split(","))
        return helper(nodes)
```

### Level-Order Traversal Implementation
```python
from collections import deque

class LevelOrderCodec:
    def serialize(self, root):
        if not root:
            return ""
        
        result = []
        queue = deque([root])
        
        while queue:
            node = queue.popleft()
            if node:
                result.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append("#")
                
        while result and result[-1] == "#":
            result.pop()
            
        return ",".join(result)
    
    def deserialize(self, data):
        if not data:
            return None
        
        values = data.split(",")
        root = TreeNode(int(values[0]))
        queue = deque([root])
        i = 1
        
        while queue and i < len(values):
            node = queue.popleft()
            
            if i < len(values) and values[i] != "#":
                node.left = TreeNode(int(values[i]))
                queue.append(node.left)
            i += 1
            
            if i < len(values) and values[i] != "#":
                node.right = TreeNode(int(values[i]))
                queue.append(node.right)
            i += 1
            
        return root
```

## Complexity Analysis
| Traversal Method   | Time Complexity | Space Complexity |
|---------------------|-----------------|------------------|
| **Preorder**       | O(n)            | O(n)             |
| **Level-Order**    | O(n)            | O(n)             |

## Improvements and Fixes
1. **Preorder Implementation**:
   - Added null check in `deserialize` method to handle empty inputs.
   - Improved explicit handling of edge cases (e.g., empty trees).

2. **Level-Order Implementation**:
   - Removed trailing `#` in serialized string for compactness.
   - Fixed bounds checking during deserialization.
   - Ensured proper queue management for `None` nodes.

3. **General Improvements**:
   - Added comprehensive test cases to validate both implementations.
   - Separated implementations into distinct classes for clarity.
   - Optimized serialization to minimize storage.

## Test Cases

### Test Case 1: Complete Binary Tree
**Tree:**
```
      1
     / \
    2   3
   / \
  4   5
```
- Preorder Serialized: `"1,2,4,#,#,5,#,#,3,#,#"`
- Level-Order Serialized: `"1,2,3,4,5"`

### Test Case 2: Single Node Tree
**Tree:**
```
  1
```
- Preorder Serialized: `"1,#,#"`
- Level-Order Serialized: `"1"`

### Test Case 3: Empty Tree
**Tree:** `None`
- Preorder Serialized: `"#"`
- Level-Order Serialized: `""`

### Test Function
```python
def test_codec(codec, test_cases):
    for i, (root, expected_serial) in enumerate(test_cases):
        print(f"\nTest case {i + 1}:")
        serialized = codec.serialize(root)
        print(f"Expected serialized: {expected_serial}")
        print(f"Actual serialized:   {serialized}")
        assert serialized == expected_serial, f"Serialization failed for test case {i + 1}"
        
        deserialized = codec.deserialize(serialized)
        reserialized = codec.serialize(deserialized)
        print(f"Reserialized:        {reserialized}")
        assert reserialized == serialized, f"Deserialization failed for test case {i + 1}"
```

## Clarification
The input/output format is the same as how LeetCode serializes a binary tree. You do not necessarily need to follow this format, so please be creative and come up with different approaches yourself. For more details, refer to the [official LeetCode guide on creating test cases](https://support.leetcode.com/hc/en-us/articles/32442719377939-How-to-create-test-cases-on-LeetCode#h_01J5EGREAW3NAEJ14XC07GRW1A).

