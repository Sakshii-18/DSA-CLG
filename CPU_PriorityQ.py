class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    # Add process acc to priority
    def enqueue(self, new_node):
        if self.front == None:
            self.front = new_node
            return

        # Add at front if priority is highest
        if new_node.priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return

        # Find the correct position
        temp = self.front
        while temp.next and temp.next.priority <= new_node.priority:
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    # Remove process w highest priority
    def dequeue(self):
        if self.front == None:
            print("Queue is empty")
        else:
            temp = self.front
            print("Executed Process:", temp.pid, temp.name)
            self.front = self.front.next

    # Display next process to execute
    def display_next(self):
        if self.front == None:
            print("No process available")
        else:
            print("Next Process:", self.front.pid,
                  self.front.name, self.front.priority)

    # Display all pending processes
    def display_all(self):
        temp = self.front

        if temp == None:
            print("Queue is empty")
            return

        while temp:
            print(temp.pid, temp.name, temp.priority)
            temp = temp.next

    # Count total pending processes
    def count(self):
        temp = self.front
        c = 0

        while temp:
            c = c + 1
            temp = temp.next

        print("Total Processes:", c)


# Main Program
pq = PriorityQueue()

# Add processes
pq.enqueue(Node(101, "System Process", 1))
pq.enqueue(Node(102, "Interactive Process", 2))
pq.enqueue(Node(103, "Background Process", 3))
pq.enqueue(Node(104, "Low Priority Process", 4))

print("All Processes:")
pq.display_all()

print("\nExecuting Process:")
pq.dequeue()

print("\nNext Process:")
pq.display_next()

print("\nRemaining Processes:")
pq.display_all()

print("\nTotal Processes:")
pq.count()