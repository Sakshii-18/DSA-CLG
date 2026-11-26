class NOde:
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
            while True : #left subtree
                if new_node.data < temp.data:
                    if temp.left is None :
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                        
                else:#right subtree
                    if temp.right is None :
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right
                        
    def del_node(self,rt,val):
        if rt is None:
            return rt
        if val<rt.data:
            rt.left = self.del_node(rt.left,val)
        elif val>rt.data:
            rt.right = self.del_node(rt.right,val)
        else:
            if rt.left is None:#node w right child only
                return rt.right
            if rt.right is None: #Node w left child only
                return rt.left
            #Node has both left and right children
            succ=self.get_successor(rt)
            rt.data=succ.data
            rt.right=self.del_node(rt.right,succ.data)
        return rt

    def get_successor(self,temp):
        temp=temp.right
        while temp is not None and temp.left is not None :
            temp=temp.left
        return temp
                
                        
    def inorder(self,rt):
        if rt is None:
            return
        else :
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)
            
    def preorder(self,rt):
            if rt is None:
                return
            else :
                print(rt.data,end=" ")
                self.preorder(rt.left)
                self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return
        else :
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end=" ")
            
    def level_order(self,rt): #aka BFS
        if rt is None:
            print("BST is empty")
            return
        arr =[]
        cnt =0
        arr.append(rt)
        while(cnt<len(arr)):
            temp = arr[cnt]
            cnt +=1
            print(temp.data, end = " ")
            if temp.left:
                arr.append(temp.left)
            if temp.right:
                arr.append(temp.right)
                
    def level_wise_cnt(self,rt): #level_wise_count
        if rt is None:
            print("BST is empty")
            return
        arr =[]
        cnt =0
        level = 0
        arr.append(rt)
        while(cnt<len(arr)):
            node_count = len(arr)-cnt  #level wise node count
            print("\nLevel No : ", level, end= " ")
            for i in range(node_count):
                temp = arr[cnt]
                cnt +=1
                print(temp.data, end = " ")
                if temp.left:
                    arr.append(temp.left)
                if temp.right:
                    arr.append(temp.right)
            level+=1
        print("\n height of a tree : ",level) #extra que : height of node or tree
    
b1 = BST()
b1.insert(NOde(100))
b1.insert(NOde(10))
b1.insert(NOde(450))
b1.insert(NOde(0))
b1.insert(NOde(65))
b1.insert(NOde(300))


print("\n---After Inorder : ")
b1.inorder(b1.root)

print("\n---After level wise Traverse :")
b1.level_order(b1.root)

print("\n---After Level wise count : ")
b1.level_wise_cnt(b1.root)

print("\n---After  Preorder : ")
b1.preorder(b1.root)

print("\n---After Postorder : ")
b1.postorder(b1.root)

b1.del_node(b1.root,450)
print("---After deletion :")
b1.inorder(b1.root)



    


