class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None
        
class BST:
    def __init__(self):
        self.root = None
        self.cnt = 0
        
    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                        
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right
                        
    def inorder(self,rt):
        if rt is None:
            return
        self.inorder(rt.left)
        print(rt.data,end=" ")
        self.inorder(rt.right)
        
    def preorder(self,rt):
        if rt is None:
            return
        print(rt.data,end=" ")
        self.preorder(rt.left)
        self.preorder(rt.right)
        
    def count_leaf(self,rt):
        if rt is None:
            return
        self.count_leaf(rt.left)
        if rt.left is None and rt.right is None:
            self.cnt +=1
        self.count_leaf(rt.right)        
        
    def maxmin(self,rt):
        if rt is None:
            return
        else:
            temp = rt
            temp2 = rt
            while temp.left:
                temp = temp.left
            print("min : ",temp.data)
            
            while temp2.right:
                temp2 = temp2.right
            print("max :" , temp2.data)
                        
b = BST()

b.insert(Node(77))
b.insert(Node(100))
b.insert(Node(80))
b.insert(Node(70))
b.insert(Node(65))

print("Inorder : ")
b.inorder(b.root)

print("\n Preorder :")
b.preorder(b.root)


b.count_leaf(b.root)
print("\n count total leaf : ",b.cnt)

b.maxmin(b.root)


                    