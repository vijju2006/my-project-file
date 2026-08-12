#implement a customer service queue the program should support following add,serve,display front,display waiting
queue = []

while True:
    print("\n1. Add Customer")
    print("2. Serve Customer")
    print("3. Display Waiting Customers")
    print("4. Display Front Customer")
    print("5. Display Total Customers")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter Customer Name: ")
        queue.append(name)

    elif choice == 2:
        if len(queue) > 0:
            print("Serving:", queue.pop(0))
        else:
            print("No Customers")

    elif choice == 3:
        if len(queue) > 0:
            print("Waiting Customers:")
            for i in queue:
                print(i)
        else:
            print("Queue Empty")

    elif choice == 4:
        if len(queue) > 0:
            print("Front Customer:", queue[0])
        else:
            print("Queue Empty")

    elif choice == 5:
        print("Total Customers:", len(queue))

    elif choice == 6:
        break

    else:
        print("Invalid Choice")