
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            return None

        temp = self.top
        self.top = self.top.next
        return temp.data


class Queue:
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self, new_node):
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front is None:
            return None

        temp = self.front
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return temp.data

    def is_empty(self):
        return self.front is None

    def print_queue(self):
        temp = self.front
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


def reverse_queue(q):
    st = Stack()

    # Step 1: Remove elements from Queue and push into Stack
    while not q.is_empty():
        st.push(Node(q.dequeue()))

    # Step 2: Pop elements from Stack and insert into Queue
    while not st.is_empty():
        q.enqueue(Node(st.pop()))


# Main program
q = Queue()

q.enqueue(Node(15))
q.enqueue(Node(25))
q.enqueue(Node(50))
q.enqueue(Node(20))
q.enqueue(Node(30))

print("Original Queue:")
q.print_queue()

reverse_queue(q)

print("Reversed Queue:")
q.print_queue()
