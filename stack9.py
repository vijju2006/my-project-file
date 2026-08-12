#evaluate a postfix expression
expression=input("enter postfix exprssion:")
stack=[]
for ch in expression:
    if ch.isdigit():
        stack.append(int(ch))
    else:
        b=stack.pop()
        a=   
