# 2027-01-02 - Linked List Cycle (Easy)
# Floyd's tortoise and hare: if pointers meet, there is a cycle.

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
