#reverse 
queue = list(map(int, input("Enter queue elements: ").split()))

stack = []

while len(queue) > 0:
    stack.append(queue.pop(0))

while len(stack) > 0:
    queue.append(stack.pop())

print("Reversed Queue:")
for i in queue:
    print(i, end=" ")