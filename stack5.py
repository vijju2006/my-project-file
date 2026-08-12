#copy element
class stack:
    def __init__(self):
        self.stack=[]
    def push(self,item):
        self.stack.append(item)
        print(item,"pushed into stack")
    def pop(self):
        if len(self.stack)==0:
            print("stack underflow")
        else:
            print("popped element:",self.stack.pop())
    def peek(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            print("top element:",self.stack[-1])
    def display(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            ("stack:",self.stack)
    def copy_stack(self):
        copied_stack=stack()
        for item in self.stack: 
            copied_stack.push(item)
        return copied_stack           
s=stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.pop()
s.peek()
s.display() 
s.copy_stack()
s.display()                                          
            