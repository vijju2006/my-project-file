#using linkedlist stack implimentation
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top=None
    def push(self,data):
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node
        print(data,"pushed into stack")
    def pop(self):
        if self.top is None:
            print("stack underflow")
            return
        temp=self.top
        print("popped element:",temp.data) 
        self.top=self.top.next
    def peek(self):
        if self.top is None:
            print("stack is empty")
        else:
            print("top element:",self.top.data)
    def display(self):
        if self.top is None:
            print("stack is empty")
            return
        temp=self.top
        print("stack=",end=" ")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()
    def stack_operations(self):
        s=stack()
        s.push(10)
        s.push(20) 
        s.push(30) 
        s.push(40) 
        s.push(50) 
        s.pop()
        s.peek()
        s.display()
s=stack()
s.stack_operations()       
                                   
