history = []
back = []

while True:
    print("\n1. Visit New Page")
    print("2. View Browsing History")
    print("3. Back")
    print("4. View Last Visited Page")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        page = input("Enter Website: ")
        history.append(page)

    elif ch == 2:
        print("Browsing History:", history)

    elif ch == 3:
        if len(history) > 0:
            page = history.pop()
            back.append(page)
            print("Back from", page)
        else:
            print("No History")

    elif ch == 4:
        if len(back) > 0:
            print("Last Visited:", back[-1])
        else:
            print("No Previous Page")

    elif ch == 5:
        break