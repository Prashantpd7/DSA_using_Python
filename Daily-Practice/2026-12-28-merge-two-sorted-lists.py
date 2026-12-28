# Merge Two Sorted Lists (LeetCode 21, Easy)
# Date: 2026-12-28
# Merge two sorted linked lists into one sorted list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_lists(list1, list2):
    """Dummy head; always attach the smaller current node."""
    dummy = ListNode()
    tail = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next, list1 = list1, list1.next
        else:
            tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 or list2
    return dummy.next


def build(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


if __name__ == "__main__":
    node = merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))
    out = []
    while node:
        out.append(node.val)
        node = node.next
    print(out)  # [1, 1, 2, 3, 4, 4]
