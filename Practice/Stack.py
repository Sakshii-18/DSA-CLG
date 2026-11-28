class Node :
    def __init__(self,value):
        self.data = value
        self.next = None
        
class stack1:
    def __init__(self):
        self.top = None
        
    def isempty(self):
        return self.top is None
    
    def push(self,new_node):
        new_node.next = self.top
        self.top = new_node
        
    def pop(self):
        temp = self.top
        print("popped elements : ")
        self.top = self.top.next
        
    def rev(self):
        temp = self.top
        while temp is not None:
            s2.push(Node(temp.data))
            temp = temp.next
                
    def display(self):
        temp = self.top
        print("stack elements :")
        while temp:
            print(temp.data)
            temp = temp.next
        
s = stack1()
s2 = stack1()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.push(Node(40))
s.display()
s.pop()
s.display()
s.rev()
s2.display()