
#merge two queues into a single queue while preserving the element
queue1 = list(map(int, input("Enter Queue1: ").split()))
queue2 = list(map(int, input("Enter Queue2: ").split()))

merged = []

while len(queue1) > 0:
    merged.append(queue1.pop(0))

while len(queue2) > 0:
    merged.append(queue2.pop(0))

print("Merged Queue:")
for i in merged:
    print(i, end=" ")