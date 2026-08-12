queue1 = list(map(int, input("Enter Queue1: ").split()))
queue2 = list(map(int, input("Enter Queue2: ").split()))

if queue1 == queue2:
    print("Queues are Equal")
else:
    print("Queues are Not Equal")