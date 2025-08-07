from dataclasses import dataclass
from typing import Any

@dataclass
class SinglyLinkedListNode:
    data: int
    next: Any
    def __hash__(self):
        return hash(self.data)

def has_cycle(head: SinglyLinkedListNode):
    seen = set()
    while head: 
        if head in seen: 
            return 1 
        seen.add(head)
        head = head.next
    return 0

if __name__ == '__main__':
    llist = SinglyLinkedListNode(1, None)
    llist.next = SinglyLinkedListNode(2, None)
    llist.next.next = llist
    print(has_cycle(llist))

    #Now one with no cycle
    llist = SinglyLinkedListNode(1, None)
    llist.next = SinglyLinkedListNode(2, None)
    llist.next.next = SinglyLinkedListNode(3, None)
    print(has_cycle(llist))
    

