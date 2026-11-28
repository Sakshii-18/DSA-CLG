class Node:
    def __init__(self,value):
        self.data = value
        self.next = None
        
class SCL:
    def __init__(self):
        self.head = None
        
    def append(self,new_node):
        if self.head == None:
            self.head = new_node
            
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
        new_node.next = self.head
        
    def insert(self,new_node,pos):
        if pos == 1:
            temp = self.head
            while temp.next !=self.head:
                temp = temp.next
            new_node.next = self.head
            self.head = new_node
            temp.next = self.head
            
        else:
            temp =self.head
            p =1
            while p != pos-1 and temp.next != self.head:
                temp = temp.next
                p+=1
            new_node.next = temp.next
            temp.next = new_node
            
    def delete(self,value):
        temp = self.head
        prev = None
        if value == self.head.data:
            while temp.next != self.head:
                temp = temp.next
            self.head = self.head.next
            temp.next = self.head
        else:
            while temp.data != value and temp :
                prev = temp
                temp = temp.next
                if temp == self.head:
                    print("list empty")
                    return
            prev.next = temp.next
            temp = None
            
           
        
        
        
                
            
    def display(self):
        temp = self.head
        if self.head is None:
            print("List is empty")
            return
        else:
            while True:
                print(temp.data,end=" ")
                temp = temp.next
                if temp == self.head:
                    break
                
l = SCL()
l.append(Node(10))
l.append(Node(20))
l.append(Node(30))
l.append(Node(40))
l.append(Node(50))
print("Append :")
l.display()
l.insert(Node(7),2)
print("\ninsert :")
l.display()
print("\n delete :")
l.delete(30)
l.display()