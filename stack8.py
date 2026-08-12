#convert infix precedence to postfix precedence
def precedence(operator):
    if operator == '+' or operator == '-':
        return 1
    elif operator =='*' or operator =='/':
        return 2
    elif operator == '^':
        return 3
    return 0
infix=input("enter infix expression:")
stack=[]
postfix=""
for ch in infix:
    if ch.isalnum():
        postfix += ch
    elif ch=='(':
        stack.append(ch)
    elif ch==')':
        while stack and stack[-1]!='(':
            postfix.append(stack.pop())
        stack.pop()
    else:
        while stack and precedence(stack[-1])>=precedence(ch):
            postfix+=stack.pop()
        stack.append(ch)
while stack:
    postfix+=stack.pop()
print("the postfix expression is:",''.join(postfix))    
                                

