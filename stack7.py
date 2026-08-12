#write a program to check the balanced parentheses in an expression
class Stack:
    def __init__(self):
        self.stack = []
    def push(self, item):
        self.stack.append(item)
    def pop(self):
        if len(self.stack) == 0:
            return None
        else:
            return self.stack.pop()
    def peek(self):
        if len(self.stack) == 0:
            return None
        else:
            return self.stack[-1]
    def is_empty(self):
        return len(self.stack) == 0
    def check_balanced_parentheses(self, expression):
        for char in expression:
            if char in "({[":
                self.push(char)
            elif char in ")}]":
                if self.is_empty():
                    return False
                top = self.pop()
                if (top == '(' and char != ')') or (top == '{' and char != '}') or (top == '[' and char != ']'):
                    return False
        return self.is_empty()
    def stack_operations(self):
        expression = input("Enter an expression to check for balanced parentheses: ")
        if self.check_balanced_parentheses(expression):
            print("The parentheses in the expression are balanced.")
        else:
            print("The parentheses in the expression are not balanced.")
s = Stack()
s.stack_operations()