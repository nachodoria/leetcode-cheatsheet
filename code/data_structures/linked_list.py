from typing import Any


class ListNode:
    def __init__(self, data: Any) -> None:
        self.data = data  # value stored in the node
        self.next = None  # link to the next node

    def __repr__(self) -> str:
        return f'[{self.data}]'


class LinkedList:
    def __init__(self) -> None:
        self.head = None  # empty list

    def append(self, data: Any) -> None:
        if not self.head:  # empty list: the new node is the head
            self.head = ListNode(data)
            return

        curr = self.head

        while curr.next:  # walk to the last node, O(n)
            curr = curr.next

        curr.next = ListNode(data)  # link the new node at the end

    def delete(self, data: Any) -> None:
        if not self.head:
            return

        if self.head.data == data:  # removing the head
            self.head = self.head.next
            return

        prev = None
        curr = self.head

        while curr:
            if curr.data == data:
                prev.next = curr.next  # skip over the node
                return

            prev = curr  # remember the node behind
            curr = curr.next

    def reverse(self) -> None:
        prev = None
        curr = self.head

        while curr:
            nxt = curr.next
            curr.next = prev  # point backwards
            prev = curr
            curr = nxt

        self.head = prev  # old tail is the new head

    def __repr__(self) -> str:
        if not self.head:
            return 'None'

        nodes = []
        node = self.head

        while node:
            nodes.append(repr(node))
            node = node.next

        return ' -> '.join(nodes) + ' -> None'
