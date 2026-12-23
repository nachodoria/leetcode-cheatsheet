from typing import Any


class ListNode:
    def __init__(self, data: Any) -> None:
        self.data = data
        self.prev = None  # link to the previous node
        self.next = None  # link to the next node

    def __repr__(self) -> str:
        return f'[{self.data}]'


class DoublyLinkedList:
    def __init__(self) -> None:
        self.head = None  # empty list

    def append(self, data: Any) -> None:
        if not self.head:
            self.head = ListNode(data)
            return

        curr = self.head

        while curr.next:  # walk to the last node, O(n)
            curr = curr.next

        new_node = ListNode(data)
        curr.next = new_node  # link forward
        new_node.prev = curr  # link back

    def delete(self, data: Any) -> None:
        if not self.head:
            return

        if self.head.data == data:  # removing the head
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            return

        curr = self.head
        while curr:
            if curr.data == data:
                prev_node = curr.prev
                prev_node.next = curr.next  # skip over the node
                if curr.next:
                    curr.next.prev = prev_node  # fix the back link too
                return
            curr = curr.next

    def reverse(self) -> None:
        curr = self.head
        prev = None

        while curr:
            nxt = curr.next
            curr.next = prev  # swap the direction of both links
            curr.prev = nxt
            prev = curr
            curr = nxt

        self.head = prev  # old tail is the new head

    def __repr__(self) -> str:
        if not self.head:
            return 'None'

        nodes = []
        curr = self.head

        while curr:
            nodes.append(repr(curr))
            curr = curr.next

        return ' <-> '.join(nodes) + ' <-> None'
