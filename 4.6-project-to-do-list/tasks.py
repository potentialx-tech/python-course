# To-do list in the console
tasks = []

while True:
    print("1) View  2) Add  3) Done  4) Delete  5) Quit")
    option = input("Option: ")

    if option == "1":
        if len(tasks) == 0:
            print("You have no tasks.")
        for i in range(len(tasks)):
            if tasks[i]["done"]:
                box = "[x]"
            else:
                box = "[ ]"
            text = tasks[i]["text"]
            print(f"{i + 1}. {box} {text}")

    elif option == "2":
        text = input("New task: ")
        tasks.append({"text": text, "done": False})
        print("Task added.")

    elif option == "3":
        number = int(input("Task number: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            print("Well done!")
        else:
            print("That number doesn't exist.")

    elif option == "4":
        number = int(input("Task number: "))
        if 1 <= number <= len(tasks):
            deleted = tasks.pop(number - 1)
            print("Deleted:", deleted["text"])
        else:
            print("That number doesn't exist.")

    elif option == "5":
        print("See you later!")
        break

    else:
        print("Invalid option.")
