# Definition for singly-linked list.
class ListNode:
	def __init__(self, x):
		self.val = x
		self.next = None

class Solution:
    """
    # @param A: head node of linked list
    # @return the head node in the linked list
    """
    def reverse_linked_list(self, head):
        # Approach: We need three pointers to solve this problem
        prev = None
        curr = head
        while curr != None:
            # Initialize the forw pointer inside the loop is the tricky note here.
            forw = curr.next
          
            # Reverse the pointers now
            curr.next = prev
          
            # Move the prev and forward pointers now
            prev = curr
            curr = forw
          
        # After end of the loop, the prev pointer will be the new head for the reversed list.
        return prev

    def create_linked_list( self, arr ):
        N = len( arr )
        if N == 0:
            # Return None when Array is empty
            return None
        else:
            # Create the head node of the Linked List here
            head = ListNode( arr[0] )

        # Iterate over the array elements and create the linked list
        temp = head
        for i in range( 1, N ):
            # Create the new node
            new_node = ListNode( arr[i] )

            # Link the parent node to the new node created above.
            temp.next = new_node

            # Make the temp node always point to the new node created above
            temp = temp.next

        # Return the head node reference
        return head

    def print_linked_list( self, head ):
        temp = head

        while temp != None:
            print( f"{temp.val} ->", sep = "", end = " " )
            temp = temp.next

        print()

def main():
    A = [1, 2, 3, 4]
    obj = Solution()
    head = obj.create_linked_list( A )
    print( "PRINT THE ORIGINAL LINKED LIST: ")
    obj.print_linked_list( head )
    new_head = obj.reverse_linked_list( head )

    print( "PRINT THE REVERSED LINKED LIST: ")
    obj.print_linked_list( new_head )

if __name__ == '__main__':
    main()

