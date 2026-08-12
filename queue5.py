#rotate a queue by k positions
queue = list(map(int, input("Enter queue elements: ").split()))

k = int(input("Enter K: "))

for i in range(k):
    first = queue.pop(0)
    queue.append(first)

print("Rotated Queue:")
for i in queue:
    print(i, end=" ")