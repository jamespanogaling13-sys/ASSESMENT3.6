class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


# Preorder: Root, Left, Right
def preorder(root, result):
    if root is None:
        return
    result.append(root.data)
    preorder(root.left, result)
    preorder(root.right, result)


# Postorder: Left, Right, Root
def postorder(root, result):
    if root is None:
        return
    postorder(root.left, result)
    postorder(root.right, result)
    result.append(root.data)


if __name__ == "__main__":
    root = Node('J')

    root.left = Node('A')
    root.right = Node('M')

    root.left.left = Node('E')
    root.left.right = Node('S')

    root.right.left = Node('P')
    root.right.right = Node('A')

    root.left.left.left = Node('N')
    root.left.left.right = Node('O')

    root.left.right.left = Node('G')
    root.left.right.right = Node('A')

    root.right.left.left = Node('L')
    root.right.left.right = Node('I')

    root.right.right.left = Node('N')
    root.right.right.right = Node('G')

    print("BINARY TREE - JAMES PANOGALING")

    pre = []
    preorder(root, pre)
    print("\nPreorder Traversal:")
    print(" ".join(pre))

    post = []
    postorder(root, post)
    print("\nPostorder Traversal:")
    print(" ".join(post))