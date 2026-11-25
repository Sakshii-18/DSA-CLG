class Node:
    def __init__(self,value):
        self.data = value
        self.next = None
        
class SLL:
    def __init__(self):
        self.head = None
    
    def append(self,new_node):
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
        
            
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()
            
    def insert(self,new_node,pos):
        p = 1
        if pos ==1 or self.head is None:
            new_node.next = self.head
            self.head = new_node
            
        else:
            temp = self.head
            while (p != pos-1 and temp.next):
                temp = temp.next
                p +=1
            new_node.next = temp.next
            temp.next = new_node
        
        
    def delete(self,value):
        if self.head is None:
            return
        temp = self.head
        if (value == temp.data):
            self.head = self.head.next
            return
        else:
            while(temp and temp.data != value):
                prev = temp
                temp = temp.next
            if temp is None:
                return
            prev.next = temp.next
            temp = None
     
            
            
            
            
l1 = SLL()
l1.append(Node(7))
l1.append(Node(18))
l1.display()
l1.insert(Node(30),2)
l1.insert(Node(40),3)
l1.insert(Node(50),4)
l1.insert(Node(60),5)
l1.display()
l1.delete(50)
l1.display()
