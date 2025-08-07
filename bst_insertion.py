class Node:
    def __init__(self, info):
        self.info = info  
        self.left = None  
        self.right = None 
        self.level = None 

    def __str__(self):
        return str(self.info) 

def preOrder(root):
    if root == None:
        return
    print (root.info, end=" ")
    preOrder(root.left)
    preOrder(root.right)
    
class BinarySearchTree:
    def __init__(self): 
        self.root = None

#Node is defined as
#self.left (the left child of the node)
#self.right (the right child of the node)
#self.info (the value of the node)

    def insert_node( self, r, val:int ):
        if val < r.info:
            if r.left: 
                self.insert_node( r.left, val) 
            else:
                r.left = Node(val)
        elif val> r.info: 
            if r.right: 
                self.insert_node( r.right, val) 
            else:
                r.right = Node(val)

    def insert(self, val):
        if self.root is None : self.root = Node(val)
        else:
            self.insert_node( self.root, val)
        return self.root


if __name__ == '__main__':
    tree = BinarySearchTree()
    #t = int(input())
    arr = [4,2,3,1,7,6]
    #list(map(int, input().split()))

    for i in range(len(arr)):
        tree.insert(arr[i])

    preOrder(tree.root)
