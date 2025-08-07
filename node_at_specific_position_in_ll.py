from dataclasses import dataclass
from typing import Any

#
# Complete the 'insertNodeAtPosition' function below.
#
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts following parameters:
#  1. INTEGER_SINGLY_LINKED_LIST llist
#  2. INTEGER data
#  3. INTEGER position
#



@dataclass
class SinglyLinkedListNode:
    data: int
    next: Any
    def __str__(self):
        result = ""
        c = self
        while c:
            result += f"{c.data}->"
            c = c.next
        return result



def insertNodeAtPosition(llist:SinglyLinkedListNode, data:int, position:int):
    curr = llist
    for _ in range( position-1): 
        curr = curr.next 
    prev = curr.next        
    curr.next = SinglyLinkedListNode( data,prev)
    return llist


def create_linked_list(values):
    """Create a linked list from a list of values."""
    if not values:
        return None
    
    head = SinglyLinkedListNode(data=values[0], next=None)
    current = head
    
    for value in values[1:]:
        current.next = SinglyLinkedListNode(data=value, next=None)
        current = current.next
    
    return head


    
if __name__ == '__main__':
    llist = create_linked_list([1, 2, 3, 4, 5])
    print(insertNodeAtPosition(llist, 8, 3))   # 1->2->8->3->4->5->
