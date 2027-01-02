# Definition for singly-linked list.
from collections import deque


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        queue = deque()
        itr = head
        while itr:
            queue.append(itr.val)
            itr = itr.next

        result = 0
        while queue:
            left = queue.popleft()
            right = queue.pop()
            result = max(result, left+right)

        return result


if __name__ == "__main__":
    List = ListNode(4, ListNode(2, ListNode(2, ListNode(3))))

    ans = Solution().pairSum(List)
    print(ans)


