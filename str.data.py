# Связаный список
from nt import remove
from traceback import print_list
from turtledemo.clock import current_day


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        node = Node(value) # хранит в себе значение val. и ссылку next (новый узел)
        if  self.head is None: # когда список пуст
            self.head = node
            return
        cur = self.head
        while cur.next: #последовательно посещаем все элементы
            cur = cur.next
        cur.next = node # Цепляем новый узел

    def print_list(self):
        cur = self.head
        while cur:
            print(cur.value, end="->")
            cur = cur.next
        print("None")

# test


    def delete_tail(self):
        if not self.head or not self.head.next:
            self.head = None
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next.next
            curr.next = None
    def delete_by_value(self, value):
        if self.head is None:
            return
        curr = self.head
        while curr.next is not None and curr.next.data != value:
            curr = curr.next
        if curr.next is not None:
            curr.next.next

if __name__ == "__main__":
    list = LinkedList()  # связаный список
    list.append(7)
    list.append(8)
    list.append(6)
    list.append(3)
    list.print_list()
    list.delete_tail()
    list.print_list()
    list.delete_by_value()
    list.print_list()


