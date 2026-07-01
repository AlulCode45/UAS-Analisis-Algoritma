class Node:
    """Node untuk Linked List"""
    def __init__(self, data):
        self.data = data
        self.next = None


class StudentLinkedList:
    """Linked List untuk menyimpan data siswa"""
    def __init__(self):
        self.head = None

    def append(self, student):
        new_node = Node(student)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def from_list(self, py_list):
        self.head = None
        for student in py_list:
            self.append(student)

    def is_empty(self):
        return self.head is None

    def size(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count


class Queue:
    """Struktur data Queue (FIFO)"""
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def enqueue_front(self, item):
        """Menambahkan item di depan antrean (berguna untuk Undo)"""
        self.items.insert(0, item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def peek(self):
        if not self.is_empty():
            return self.items[0]
        return None


class Stack:
    """Struktur data Stack (LIFO)"""
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
