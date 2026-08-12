#write a program to delete all element in stack
class Stack:
    def __init__(self):
        self.stack = []
    def push(self, item):
        self.stack.append(item)
        print(item, "pushed into stack")
    def pop(self):
        if len(self.stack) == 0:
            print("stack underflow")
            return None
        else:
            return self.stack.pop()
    def peek(self):
        if len(self.stack) == 0:
            print("The stack is empty")
            return None
        else:
            return self.stack[-1]
    def display(self):
        if len(self.stack) == 0:
            print("stack is empty")
        else:
            print("stack:", self.stack)
    def delete_stack(self):
        self.stack.clear()
        print("All elements deleted from the stack")
    def stack_operations(self):
        s = Stack()
        s.push(10)
        s.push(20)
        s.push(30)
        s.push(40)
        print("The elements in the stack are:")
        s.display()
        s.delete_stack()
        print("After deleting all elements:")
        s.display()
s = Stack()
s.stack_operations()