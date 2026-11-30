class Node:
    def __init__(self, data):
        self.data = data
        self.next = None  # Fixed: changed from built-in 'next' to 'None'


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
            print("STACK IS EMPTY")
            return None
        popped_data = self.top.data
        self.top = self.top.next
        return popped_data

    def print(self):
        temp = self.top
        print("Stack elements (Top to Bottom):")
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None\n")


class Queue:
    def __init__(self):
        self.Front = self.Rear = None

    def enqueue(self, new_node):
        if self.Rear:
            self.Rear.next = new_node
            self.Rear = new_node
        else:
            self.Front = self.Rear = new_node

    def dequeue(self):
        if self.Front:
            dequeue_data = self.Front.data
            self.Front = self.Front.next
            if self.Front is None:
                self.Rear = None
            return dequeue_data  # Fixed: actually return the dequeued data
        else:
            print("QUEUE IS EMPTY")
            return None

    def is_empty(self):
        return self.Front is None  # Fixed: matched capitalization of self.Front

    def print(self):
        temp = self.Front
        print("Queue elements (Front to Rear):")
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None\n")


def reverse_stack(st):
    q = Queue()
    
    # Step 1: Pop all elements from stack and enqueue into queue
    while not st.is_empty():
        q.enqueue(Node(st.pop()))
        
    # Step 2: Dequeue all elements from queue and push back into stack
    while not q.is_empty():
        st.push(Node(q.dequeue()))


# --- Example Usage ---
st = Stack()
st.push(Node(15))
st.push(Node(25))
st.push(Node(50))
st.push(Node(20))
st.push(Node(30))  # 30 is at the top

print("Before reversing:")
st.print()

reverse_stack(st)

print("After reversing:")
st.print()  # 15 is now at the top
