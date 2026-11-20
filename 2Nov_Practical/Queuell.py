# Linear Queue using Linked List

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class Queue:
    def __init__(self):
        self.rear = self.front = None

    # 1. Enqueue
    def enqueue(self, new_node):
        if self.rear == None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    # 2. Dequeue
    def deq(self):
        if self.front:
            temp = self.front
            print("Deleted element :", temp.data)

            self.front = self.front.next

            if self.front == None:
                self.rear = None

            temp = None

        else:
            print("Queue is empty")

    # 3. Display
    def display(self):
        temp = self.front

        print("Queue elements :")
        while temp:
            print(temp.data)
            temp = temp.next

    # 4. Reverse Queue using Stack
    def reverse(self):
        stack = []

        while self.front:
            temp = self.front
            stack.append(temp.data)
            self.deq()

        while stack:
            self.enqueue(Node(stack.pop()))

    # 5. Merge Two Queues
    def merge(self, q2):
        if self.front == None:
            self.front = q2.front
            self.rear = q2.rear

        elif q2.front != None:
            self.rear.next = q2.front
            self.rear = q2.rear

        q2.front = q2.rear = None

    # 6. Identical
    def identical(self, q2):
        temp1 = self.front
        temp2 = q2.front

        while temp1 and temp2:
            if temp1.data != temp2.data:
                print("Queues are not identical")
                return

            temp1 = temp1.next
            temp2 = temp2.next

        if temp1 == None and temp2 == None:
            print("Queues are identical")
        else:
            print("Queues are not identical")


# Main Program

q = Queue()

print("Enqueue Elements :")
q.enqueue(Node(10))
q.enqueue(Node(20))
q.enqueue(Node(30))
q.enqueue(Node(40))

q.display()


print("\nDequeue :")
q.deq()

q.display()


# Reverse Queue
print("\nReverse Queue :")
q.reverse()
q.display()


# Second Queue
q2 = Queue()

q2.enqueue(Node(50))
q2.enqueue(Node(60))

print("\nSecond Queue :")
q2.display()


# Merge Two Queues
print("\nMerge Two Queues :")
q.merge(q2)
q.display()


# Check Identical Queues
print("\nCheck Identical :")

q3 = Queue()
q4 = Queue()

q3.enqueue(Node(10))
q3.enqueue(Node(20))

q4.enqueue(Node(10))
q4.enqueue(Node(20))

q3.identical(q4)