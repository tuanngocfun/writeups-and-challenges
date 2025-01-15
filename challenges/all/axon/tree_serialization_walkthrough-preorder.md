# Walkthrough for Binary Tree Serialization and Deserialization

This document provides a step-by-step walkthrough of the `PreorderCodec` class's `serialize` and `deserialize` methods, including detailed output comments for each step.

## Code Overview

### TreeNode Class
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

### PreorderCodec Class
```python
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

## Test Case

We will use the following binary tree for testing:

```
      1
     / \
    2   3
       / \
      4   5
```

### Test Code
```python
root = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
codec = PreorderCodec()
serialized = codec.serialize(root)
print(serialized)
deserialized = codec.deserialize(serialized)
```


- `helper(node)` is recursively called on the nodes in preorder:
  - Root (1): Add `"1,"`, then traverse left and right.
  - Left child (2): Add `"2,"`, then traverse left and right.
    - Both children are `None`: Add `"#,#"`.
  - Right child (3): Add `"3,"`, then traverse left and right.
    - Left child (4): Add `"4,"`, then traverse left and right.
      - Both children are `None`: Add `"#,#"`.
    - Right child (5): Add `"5,"`, then traverse left and right.
      - Both children are `None`: Add `"#,#"`.

#### **Deserialization**

Here’s how the deserialization works:

```python
# Test deserialization
deserialized_tree = codec.deserialize(serialized)
```

- The serialized string is split into an iterator of values: `['1', '2', '#', '#', '3', '4', '#', '#', '5', '#', '#']`.
- `helper(nodes)` processes the iterator in preorder:
  - Root (1): Create `TreeNode(1)` and recurse for left and right.
  - Left child (2): Create `TreeNode(2)` and recurse for left and right.
    - Both are `"#"`, so return `None` for both.
  - Right child (3): Create `TreeNode(3)` and recurse for left and right.
    - Left child (4): Create `TreeNode(4)` and recurse for left and right.
      - Both are `"#"`, so return `None` for both.
    - Right child (5): Create `TreeNode(5)` and recurse for left and right.
      - Both are `"#"`, so return `None` for both.

#### Final Output:
The reconstructed tree matches the original input tree.

### Detailed Breakdown of First Calls

1. **First Function Called:**
   - In `serialize`: The root node (`TreeNode(1)`) is the first to be processed.
   - In `deserialize`: The first value in the serialized string (`"1"`) is processed to create the root node.

2. **Order of Calls in Serialization (Preorder Traversal):**
   - Root → Left Subtree → Right Subtree.

3. **Order of Calls in Deserialization (Preorder Reconstruction):**
   - Root → Left Subtree → Right Subtree (matches preorder).

## Walkthrough

### `serialize` Function

1. **Initial Call**
   ```python
   helper(root)  # root is TreeNode(1)
   ```
   - `node.val` is `1`. Calls `helper(node.left)` and `helper(node.right)`.

2. **First Recursive Call**
   ```python
   helper(TreeNode(2))  # node.left is TreeNode(2)
   ```
   - `node.val` is `2`. Calls `helper(node.left)` and `helper(node.right)`.

3. **Second Recursive Call**
   ```python
   helper(None)  # node.left of TreeNode(2) is None
   ```
   - Node is `None`. Returns `"#"`.

4. **Third Recursive Call**
   ```python
   helper(None)  # node.right of TreeNode(2) is None
   ```
   - Node is `None`. Returns `"#"`.

   Returning to the first recursive call:
   ```python
   helper(TreeNode(2))  # returns "2,#,#"
   ```

5. **Fourth Recursive Call**
   ```python
   helper(TreeNode(3))  # node.right is TreeNode(3)
   ```
   - `node.val` is `3`. Calls `helper(node.left)` and `helper(node.right)`.

6. **Fifth Recursive Call**
   ```python
   helper(TreeNode(4))  # node.left of TreeNode(3) is TreeNode(4)
   ```
   - `node.val` is `4`. Calls `helper(node.left)` and `helper(node.right)`.

7. **Sixth Recursive Call**
   ```python
   helper(None)  # node.left of TreeNode(4) is None
   ```
   - Node is `None`. Returns `"#"`.

8. **Seventh Recursive Call**
   ```python
   helper(None)  # node.right of TreeNode(4) is None
   ```
   - Node is `None`. Returns `"#"`.

   Returning to the fifth recursive call:
   ```python
   helper(TreeNode(4))  # returns "4,#,#"
   ```

9. **Eighth Recursive Call**
   ```python
   helper(TreeNode(5))  # node.right of TreeNode(3) is TreeNode(5)
   ```
   - `node.val` is `5`. Calls `helper(node.left)` and `helper(node.right)`.

10. **Ninth Recursive Call**
    ```python
    helper(None)  # node.left of TreeNode(5) is None
    ```
    - Node is `None`. Returns `"#"`.

11. **Tenth Recursive Call**
    ```python
    helper(None)  # node.right of TreeNode(5) is None
    ```
    - Node is `None`. Returns `"#"`.

    Returning to the eighth recursive call:
    ```python
    helper(TreeNode(5))  # returns "5,#,#"
    ```

    Returning to the fourth recursive call:
    ```python
    helper(TreeNode(3))  # returns "3,4,#,#,5,#,#"
    ```

    Returning to the initial call:
    ```python
    helper(TreeNode(1))  # returns "1,2,#,#,3,4,#,#,5,#,#"
    ```

**Serialized Result:**
```plaintext
"1,2,#,#,3,4,#,#,5,#,#"
```

---

### `deserialize` Function

1. **Initial Call**
   ```python
   helper(iter("1,2,#,#,3,4,#,#,5,#,#".split(",")))  # nodes = iter(...)
   ```
   - `val` is `"1"`. Creates `TreeNode(1)`. Calls `helper(nodes)` for `node.left` and `node.right`.

2. **First Recursive Call**
   ```python
   helper(nodes)  # next val is "2"
   ```
   - `val` is `"2"`. Creates `TreeNode(2)`. Calls `helper(nodes)` for `node.left` and `node.right`.

3. **Second Recursive Call**
   ```python
   helper(nodes)  # next val is "#"
   ```
   - `val` is `"#"`. Returns `None`.

4. **Third Recursive Call**
   ```python
   helper(nodes)  # next val is "#"
   ```
   - `val` is `"#"`. Returns `None`.

   Returning to the first recursive call:
   ```python
   helper(nodes)  # returns TreeNode(2, None, None)
   ```

5. **Fourth Recursive Call**
   ```python
   helper(nodes)  # next val is "3"
   ```
   - `val` is `"3"`. Creates `TreeNode(3)`. Calls `helper(nodes)` for `node.left` and `node.right`.

6. **Fifth Recursive Call**
   ```python
   helper(nodes)  # next val is "4"
   ```
   - `val` is `"4"`. Creates `TreeNode(4)`. Calls `helper(nodes)` for `node.left` and `node.right`.

7. **Sixth Recursive Call**
   ```python
   helper(nodes)  # next val is "#"
   ```
   - `val` is `"#"`. Returns `None`.

8. **Seventh Recursive Call**
   ```python
   helper(nodes)  # next val is "#"
   ```
   - `val` is `"#"`. Returns `None`.

   Returning to the fifth recursive call:
   ```python
   helper(nodes)  # returns TreeNode(4, None, None)
   ```

9. **Eighth Recursive Call**
   ```python
   helper(nodes)  # next val is "5"
   ```
   - `val` is `"5"`. Creates `TreeNode(5)`. Calls `helper(nodes)` for `node.left` and `node.right`.

10. **Ninth Recursive Call**
    ```python
    helper(nodes)  # next val is "#"
    ```
    - `val` is `"#"`. Returns `None`.

11. **Tenth Recursive Call**
    ```python
    helper(nodes)  # next val is "#"
    ```
    - `val` is `"#"`. Returns `None`.

    Returning to the eighth recursive call:
    ```python
    helper(nodes)  # returns TreeNode(5, None, None)
    ```

    Returning to the fourth recursive call:
    ```python
    helper(nodes)  # returns TreeNode(3, TreeNode(4), TreeNode(5))
    ```

    Returning to the initial call:
    ```python
    helper(nodes)  # returns TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    ```

**Deserialized Tree Structure:** Matches the original input tree.

