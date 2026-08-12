# Text editor undo and redo using stack

"""class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.stack:
            return None
        return self.stack.pop()

    def is_empty(self):
        return len(self.stack) == 0

    def display(self):
        print(self.stack)


undo_stack = Stack()
redo_stack = Stack()

n = int(input('Enter number of operations: '))

for i in range(n):
    operation = input('Enter operation (undo/redo/text): ')

    if operation == 'undo':
        if not undo_stack.is_empty():
            last = undo_stack.pop()
            redo_stack.push(last)
            print('Undo:', last)
        else:
            print('Nothing to undo')

    elif operation == 'redo':
        if not redo_stack.is_empty():
            last = redo_stack.pop()
            undo_stack.push(last)
            print('Redo:', last)
        else:
            print('Nothing to redo')

    else:
        undo_stack.push(operation)
        redo_stack = Stack()   # clear redo history
        print('Added:', operation)

print('Current text operations:')
undo_stack.display()"""



#text editor
stack=[]
text=""
while True:
    print("\n---------TEXT EDITOR--------")
    print("1.add text")
    print("2.display text")
    print("3.undo")
    print("4.exit")
    choice=int(input("enter your choice:"))
    if choice==1:
        stack.append(text)
        new_text=input("enter text:")
        text+=new_text
        print("text added successfully")
    elif choice==2:
        if len(stack)==0:
            print("stack is empty")
        else:
            print(text)     
    elif choice==3:    
        if len(stack)==0:
            print("nothing to undo")
        else:
            text=stack.pop()
            print("undo successfully") 
    elif choice==4:
        print("thank you")
        break
    else:
        print("invalid choice")               
    