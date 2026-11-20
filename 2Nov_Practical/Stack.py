# Stack

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def isempty(self):
        return self.top is None

    # 1. Push
    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node

    # 2. Pop
    def pop(self):
        if self.isempty():
            print("Stack is empty")
            return None
        else:
            temp = self.top
            self.top = self.top.next
            return temp.data

    # 3. Display
    def display(self):
        temp = self.top
        print("Stack elements :")
        while temp:
            print(temp.data)
            temp = temp.next

    # 4. Reverse String using Stack
    def rev_string(self):
        s = input("Enter string : ")
        s2 = Stack()

        for i in s:
            s2.push(Node(i))

        print("Reverse String : ", end="")
        while not s2.isempty():
            print(s2.pop(), end="")
        print()

    # 5. Reverse Stack using Another Stack
    def rev(self):
        s2 = Stack()

        temp = self.top
        while temp:
            s2.push(Node(temp.data))
            temp = temp.next

        self.top = s2.top


# Main Program

s = Stack()

s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.push(Node(40))
s.push(Node(50))

s.display()

print("\nPop operation :")
print("Popped element :", s.pop())

print("\nAfter Pop :")
s.display()

print("\nReverse String :")
s.rev_string()

print("\nReverse Stack :")
s.rev()
s.display()