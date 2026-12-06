# Daily Practice - 2026-12-06
# Problem: Reverse Linked List (LeetCode 206, Easy)
# Reverse a singly linked list iteratively.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    print(to_list(reverse_list(head)))  # [4, 3, 2, 1]
