# Step 1: Define the binary tree structure
root = TreeNode(1)         # Root node with value 1
root.left = TreeNode(2)    # Left child of root
root.right = TreeNode(3)   # Right child of root
root.left.right = TreeNode(4)  # Right child of node 2
root.right.left = TreeNode(5)  # Left child of node 3

# Step 2: PreorderCodec Serialization with detailed walkthrough
class PreorderCodec:
    def serialize(self, root):
        def helper(node):
            if not node:  # Base case: node is None
                return "#"  # Return placeholder for None
            # Recursive case: process current node, then left and right children
            left_serialized = helper(node.left)  # Serialize left subtree
            # Output: Serialization of left subtree
            # For root=1, node=2: left_serialized = "#"
            right_serialized = helper(node.right)  # Serialize right subtree
            # Output: Serialization of right subtree
            # For root=1, node=3: right_serialized = "3,5,#,#,#"
            return f"{node.val},{left_serialized},{right_serialized}"  # Combine results
            # Output: Combine node value and serialized subtrees
            # For root=1: returns "1,2,#,4,#,#,3,5,#,#,#"

        return helper(root)  # Start recursion from the root

preorder_codec = PreorderCodec()
preorder_serialized = preorder_codec.serialize(root)  # Serialize the tree
# Output at this step: preorder_serialized = '1,2,#,4,#,#,3,5,#,#,#'

# Step 3: PreorderCodec Deserialization with detailed walkthrough
class PreorderCodec:
    def deserialize(self, data):
        if not data:
            return None  # Handle empty input

        def helper(nodes):
            val = next(nodes)  # Get the next value
            # Output: Process node value
            # val = '1' (root)
            if val == "#":  # Base case: None placeholder
                return None
            # Recursive case: create node and process children
            node = TreeNode(int(val))  # Create current node
            # Output: Created node with value val
            # For val='1': Created TreeNode(1)
            node.left = helper(nodes)  # Deserialize left subtree
            # Output: Left subtree deserialized
            # For root: node.left = TreeNode(2)
            node.right = helper(nodes)  # Deserialize right subtree
            # Output: Right subtree deserialized
            # For root: node.right = TreeNode(3)
            return node

        nodes = iter(data.split(","))  # Split data into values
        return helper(nodes)  # Start recursion

preorder_deserialized = preorder_codec.deserialize(preorder_serialized)  # Deserialize the serialized data
# Output: preorder_deserialized matches the original binary tree structure

# Step 4: LevelOrderCodec Serialization with detailed walkthrough
class LevelOrderCodec:
    def serialize(self, root):
        if not root:
            return ""  # Handle empty tree

        result = []  # Initialize result list
        queue = deque([root])  # Initialize queue with root

        while queue:  # Process all nodes in the queue
            node = queue.popleft()  # Dequeue node
            if node:  # Non-null node
                result.append(str(node.val))  # Add value to result
                # Output: Current result list
                # After root (1): result = ['1']
                queue.append(node.left)  # Enqueue left child
                queue.append(node.right)  # Enqueue right child
                # Output: Queue state after enqueue
                # After root: queue = [TreeNode(2), TreeNode(3)]
            else:  # Null node
                result.append("#")  # Add placeholder for None
                # Output: Current result list with '#'

        while result and result[-1] == "#":  # Trim trailing '#' symbols
            result.pop()
            # Output: Result after trimming trailing '#'

        return ",".join(result)  # Join result list into a string

levelorder_codec = LevelOrderCodec()
levelorder_serialized = levelorder_codec.serialize(root)  # Serialize the tree
# Output at this step: levelorder_serialized = '1,2,3,#,4,5'

# Step 5: LevelOrderCodec Deserialization with detailed walkthrough
class LevelOrderCodec:
    def deserialize(self, data):
        if not data:
            return None  # Handle empty input

        values = data.split(",")  # Split data into values
        root = TreeNode(int(values[0]))  # Create root node
        # Output: Created root node with value 1
        queue = deque([root])  # Initialize queue with root
        i = 1  # Initialize index for values

        while queue and i < len(values):  # Process all nodes in the queue
            node = queue.popleft()  # Dequeue node

            if i < len(values) and values[i] != "#":  # Left child exists
                node.left = TreeNode(int(values[i]))  # Create left child
                queue.append(node.left)  # Enqueue left child
                # Output: Created and enqueued left child
                # For node 1: left child = TreeNode(2)
            i += 1

            if i < len(values) and values[i] != "#":  # Right child exists
                node.right = TreeNode(int(values[i]))  # Create right child
                queue.append(node.right)  # Enqueue right child
                # Output: Created and enqueued right child
                # For node 1: right child = TreeNode(3)
            i += 1

        return root  # Return reconstructed tree

levelorder_deserialized = levelorder_codec.deserialize(levelorder_serialized)  # Deserialize the serialized data
# Output: levelorder_deserialized matches the original binary tree structure

# Final Step: Verification
# Compare preorder_serialized and levelorder_serialized with expected outputs
assert preorder_serialized == '1,2,#,4,#,#,3,5,#,#,#', "Preorder serialization failed"
assert levelorder_serialized == '1,2,3,#,4,5', "Level order serialization failed"
