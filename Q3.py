"""Question 3. Use the node and stack classes in the brief."""


# These two classes come from Question 3. A missing child is stored as None
class node:
    def __init__(self, value, parent, leftChild, rightChild):
        self.value = value
        self.parent = parent
        self.right = rightChild
        self.left = leftChild


class stack:
    def __init__(self):
        self.elements = []

    def push(self, x):
        self.elements.append(x)

    def pop(self):
        # The supplied stack removes the last item that was pushed
        return self.elements.pop(-1)

    def empty(self):
        if len(self.elements) == 0:
            return True
        else:
            return False


def preorder_values(root):
    # The input is the root node, or None for an empty tree
    # store values in visit order, the stack itself holds whole nodes
    visited_values = []
    if root is None:
        return visited_values

    waiting = stack()
    waiting.push(root)
    while not waiting.empty():
        current = waiting.pop()
        visited_values.append(current.value)

        # Right goes on first. Left then sits on top and is visited next
        # We follow only child links; a parent link would take us back up
        if current.right is not None:
            waiting.push(current.right)
        if current.left is not None:
            waiting.push(current.left)

    return visited_values


if __name__ == "__main__":
    # A has two children. B also has two, while C has only a right child
    root = node("A", None, None, None)
    root.left = node("B", root, None, None)
    root.right = node("C", root, None, None)
    root.left.left = node("D", root.left, None, None)
    root.left.right = node("E", root.left, None, None)
    root.right.right = node("F", root.right, None, None)

    print("Pre-order:", preorder_values(root))
    print("Empty tree:", preorder_values(None))
