# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    ListNode.__lt__ = lambda self, rhs: self.val < rhs.val

    def mergeKLists(self, lists: list[Optional[ListNode]]) -> Optional[ListNode]:
        i = 0
        while i < len(lists):
            if lists[i]:
                i += 1
            else:
                lists[i] = lists[-1]
                lists.pop()
        heapq.heapify(lists)
        head = curr = None
        while lists:
            cnd = heapq.heappop(lists)
            if cnd.next:
                heapq.heappush(lists, cnd.next)
            if curr:
                curr.next = curr = cnd
            else:
                head = curr = cnd
        return head
