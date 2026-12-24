# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        

#not the optimal solution but my own
    
        def the_ll(sum : int):
            p=str(sum)[::-1]
            head =ListNode()
            current=head
            for x in p:
                current.next=ListNode(int(x))
                current=current.next
            return head.next
             

        def the_no(l: ListNode | None):
            li=[]
            
            current=l
            while current is not None:
                li.append(str(current.val))
                current=current.next

            return "".join(li[::-1])
        no1=the_no(l1)
        no2=the_no(l2)
        sum=int(no1)+int(no2)
        head=the_ll(sum)
        return head
            
                











        