
# What is a Singly Linked List?

# A Singly Linked List is a linear data structure where:

# Each element is called a node

# Each node contains:
# 1 Data
# 2 Pointer (reference) to the next node

#  Unlike arrays:

# Memory is not contiguous

# Size is dynamic

# # Insertion/deletion is easy (no shifting needed)

# [10 | next] → [20 | next] → [30 | next] → [40 | None]
#   head

# First node = Head

# Last node points to None

#  4. Creating a Linked List

class Node:
    def __init__(self, data , next= None):
        self.data = data
        self.next = next

class Singly_linkedlist :
    def __init__(self , head = None):
        self = head
        

# create nodes
n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

# link them
n1.next = n2
n2.next = n3

head = n1

print (head)# 10 → 20 → 30 → None



arr = [1,2,3,4,5]
left, right = 0, len(arr)-1
while left < right:
    print(arr[left], arr[right])
    left += 1
    right -= 1
