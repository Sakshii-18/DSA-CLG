class Node :
    def __init__(self,value):
        self.data = value
        self.next = None
        

class SLL:
    
    def __init__(self):
        self.head = None
        
    def append(self,new_node):
        temp = self.head
        if self.head == None:
            self.head = new_node
        else:
            while temp.next:
                temp = temp.next
            temp.next = new_node
            
    def insert(self,new_node,pos):
        p = 1
        if pos ==1:
            new_node.next = self.head
            self.head = new_node
        else:
            temp = self.head
            while p!=pos-1:
                temp = temp.next
                p+=1
            new_node.next = temp.next
            temp.next = new_node
            
    def delete(self,value):
        if value == self.head.data:
            self.head = self.head.next
        else:
            temp = self.head
            while value!=temp.data and temp:
                prev = temp
                temp = temp.next
            prev.next = temp.next
            
    def delete_alternate(self):
        temp = self.head
        while temp != None and temp.next != None:
            temp.next = temp.next.next
            temp = temp.next
        print("\ndelete alternate :")
        
    def del_firstlast(self):
        prev = None
        temp = self.head=self.head.next
        while temp.next:
            prev = temp
            temp=temp.next
        prev.next = None
        temp = None
        print("\n del 1st and last :")
        
    def del_middle(self):
        p1 = self.head
        p2 = self.head
        
        while p2 and p2.next:
            p1 = p1.next
            p2 = p2.next.next
            
        if p1:
            print("\nMiddle Node : ",p1.data)
        else:
            print("\nList is empty")
            
            
    def display(self):
        temp = self.head
        cnt = 0
        while temp:
            cnt = cnt+1
            print(temp.data, end=" ")
            temp = temp.next
        print("\nCount :",cnt)
                
                
l = SLL()
l.append(Node(10))
l.append(Node(20))
l.append(Node(30))
l.append(Node(40))
l.append(Node(50))
l.insert(Node(20),2)
l.delete(10)
l.display()
l.del_middle()
l.display()
l.del_firstlast()
l.display()
l.delete_alternate()
l.display()

