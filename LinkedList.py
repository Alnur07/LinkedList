class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Add to begin
    def insert_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # 2. Add to end
    def insert_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # 3. Deleting last element
    def delete_last(self):
        if not self.head:
            return

        if not self.head.next:
            self.head = None
            return

        current = self.head
        while current.next.next:
            current = current.next
        current.next = None

    # 4. printing list
    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # 5. searching an element
    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    # 6. insert at position
    def insert_at_position(self, data, position):
        new_node = Node(data)

        if position == 0:
            self.insert_begin(data)
            return

        current = self.head
        for _ in range(position - 1):
            if not current:
                return
            current = current.next

        new_node.next = current.next
        current.next = new_node

    # 7. Deleting by value
    def delete_by_value(self, key):
        current = self.head

        if current and current.data == key:
            self.head = current.next
            return

        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        if current:
            prev.next = current.next

    # 8. Merge/join
    def merge(self, other):
        if not self.head:
            self.head = other.head
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = other.head

    # 9. reverse
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    # 10. Insertion sort
    def sort(self):
        sorted_list = None

        current = self.head
        while current:
            next_node = current.next

            if not sorted_list or current.data < sorted_list.data:
                current.next = sorted_list
                sorted_list = current
            else:
                temp = sorted_list
                while temp.next and temp.next.data < current.data:
                    temp = temp.next

                current.next = temp.next
                temp.next = current

            current = next_node

        self.head = sorted_list