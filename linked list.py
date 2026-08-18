''''# single linked list
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
    
head=node(10)
head.next=node(20)
head.next.next=node(30)

temp=head
while temp:
    print(temp.data,"->",end=" ")
    temp=temp.next
    
    print("null")'''


'''#insertion at begginning

class node:
    def __init__(self,data):
        self.data=data
        self.next=None
    
headnode(20)
head.next=node(30)

new_node=node(10)
new_node.next=head
head=new_node

temp=head
while temp:
    print(temp.data,"->",end=" ")
    temp=temp.next
    
 print("null")'''

'''class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

# Create linked list: 20 -> 30
head = Node(20)
head.next = Node(30)

# Insert 10 at beginning
new_node = Node(10)
new_node.next = head
head = new_node

# Print linked list
temp = head
while temp:
    print(temp.data, end=" -> ")
    temp = temp.next
print("None")'''
'''# insertion at end
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
head=node(10)
head.next=node(20)
new=node(30)
temp=head
while temp.next:
        temp=temp.next
        temp.next=new
        temp=head
        while temp:
            print(temp.data,"->",end="")
            temp=temp.next
            print("null")'''
'''#delete 1st node
class node:
    def __init__(self,data):
         self.data=data
         self.next=none
head=node(10)
head.next=node(20)
head.next.next=node(30)
head=head.next
temp=head
while temp:
     print(temp.data,"->",end="")
     temp=temp.next
     print("null")'''
'''#double linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Create nodes
a = Node(10)
b = Node(20)
c = Node(30)

# Connect nodes
a.next = b
b.prev = a

b.next = c
c.prev = b

# Forward traversal
temp = a

while temp:
    print(temp.data, end=" <-> ")
    temp = temp.next

print("None")'''
'''#circular linked kist
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Create nodes
a = Node(10)
b = Node(20)
c = Node(30)

a.next=b
b.next=c
c.next=a 

temp = a

while temp:
    print(temp.data, end=" <-> ")
    temp = temp.next
print("none")'''
