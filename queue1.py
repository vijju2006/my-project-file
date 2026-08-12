#circular queue
size = int(input("Enter the size of queue: "))

queue = [0] * size
front = -1
rear = -1

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter the value: "))

        if (rear + 1) % size == front:
            print("Queue is Full")
        else:
            if front == -1:
                front = 0

            rear = (rear + 1) % size
            queue[rear] = value
            print("Element inserted")

    elif choice == 2:
        if front == -1:
            print("Queue is Empty")
        else:
            print("Deleted:", queue[front])

            if front == rear:
                front = -1
                rear = -1
            else:
                front = (front + 1) % size

    elif choice == 3:
        if front == -1:
            print("Queue is Empty")
        else:
            print("Queue:", end=" ")
            i = front

            while True:
                print(queue[i], end=" ")

                if i == rear:
                    break

                i = (i + 1) % size

            print()

    elif choice == 4:
        print("Exit")
        break

    else:
        print("Invalid choice") 
#separate even and odd cube
#merge two queues into a single queue while preserving the element
#compare two queues  determine they contains in same order or not
#rotate a queue by k positions
#implement a customer service queue the program should support following add,serve,display front,display waiting
#webbrowser navigation system
    