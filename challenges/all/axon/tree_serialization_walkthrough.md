## Instructions: Binary Tree Serialization and Deserialization

### Step 1: Define the Binary Tree Structure

```python
# Define the binary tree structure
root = TreeNode(1)         # Root node with value 1
root.left = TreeNode(2)    # Left child of root
root.right = TreeNode(3)   # Right child of root
root.left.right = TreeNode(4)  # Right child of node 2
root.right.left = TreeNode(5)  # Left child of node 3
```

### Step 2: Preorder Serialization

#### Code Implementation

```python
class PreorderCodec:
    def serialize(self, root):
        def helper(node):
            if not node:  # Base case: node is None
                return "#"  # Return placeholder for None
            left_serialized = helper(node.left)  # Serialize left subtree
            right_serialized = helper(node.right)  # Serialize right subtree
            return f"{node.val},{left_serialized},{right_serialized}"  # Combine results

        return helper(root)  # Start recursion from the root

preorder_codec = PreorderCodec()
preorder_serialized = preorder_codec.serialize(root)  # Serialize the tree
```

#### Output Walkthrough
- Serialization result: `'1,2,#,4,#,#,3,5,#,#,#'`

---

### Step 3: Preorder Deserialization

#### Code Implementation

```python
class PreorderCodec:
    def deserialize(self, data):
        if not data:
            return None  # Handle empty input

        def helper(nodes):
            val = next(nodes)
            if val == "#":  # Base case: None placeholder
                return None
            node = TreeNode(int(val))  # Create current node
            node.left = helper(nodes)  # Deserialize left subtree
            node.right = helper(nodes)  # Deserialize right subtree
            return node

        nodes = iter(data.split(","))  # Split data into values
        return helper(nodes)  # Start recursion

preorder_deserialized = preorder_codec.deserialize(preorder_serialized)  # Deserialize the serialized data
```

#### Output Walkthrough
- Deserialized tree matches the original structure.

---

### Step 4: Level Order Serialization

#### Code Implementation

```python
class LevelOrderCodec:
    def serialize(self, root):
        if not root:
            return ""  # Handle empty tree

        result = []
        queue = deque([root])  # Initialize queue with root

        while queue:
            node = queue.popleft()
            if node:
                result.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append("#")

        while result and result[-1] == "#":  # Trim trailing placeholders
            result.pop()

        return ",".join(result)

levelorder_codec = LevelOrderCodec()
levelorder_serialized = levelorder_codec.serialize(root)  # Serialize the tree
```

#### Output Walkthrough
- Serialization result: `'1,2,3,#,4,5'`

---

### Step 5: Level Order Deserialization

#### Code Implementation

```python
class LevelOrderCodec:
    def deserialize(self, data):
        if not data:
            return None  # Handle empty input

        values = data.split(",")
        root = TreeNode(int(values[0]))  # Create root node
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

levelorder_deserialized = levelorder_codec.deserialize(levelorder_serialized)  # Deserialize the serialized data
```

#### Output Walkthrough
- Deserialized tree matches the original structure.

---

### Final Step: Verification

#### Code Implementation

```python
assert preorder_serialized == '1,2,#,4,#,#,3,5,#,#,#', "Preorder serialization failed"
assert levelorder_serialized == '1,2,3,#,4,5', "Level order serialization failed"
```

#### Output Verification
- Assertions confirm both serialization methods produce expected results.

---

### Summary

- **Preorder Serialization** encodes the tree in a depth-first manner.
- **Level Order Serialization** uses breadth-first traversal for encoding.
- Both methods enable lossless deserialization of the binary tree structure.
