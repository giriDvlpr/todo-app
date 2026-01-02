while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    match user_action:
        case "add":
            todo = input("Enter a todo: ") + '\n'

            file = open('todos.txt','r')
            todos = file.readlines()
            file.close()

            todos.append(todo)

            file = open("todos.txt",'w')
            file.writelines(todos)
            file.close()

        case "show":
            file = open('todos.txt','r')
            todos = file.readlines()
            file.close()

            # new_todos = []
            # for item in todos:
            #     new_item = item.replace('\n','')
            #     new_todos.append(new_item)

            # new_todos = [item.strip('\n') for item in todos]

            for index, item in enumerate(todos):
                item = item.strip('\n')
                show_list = f"{index + 1}. {item}"
                print(show_list)

        case "edit":
            number = int(input("Number of the todo to edit: "))
            number = number - 1
            new_todo = input("Enter new Todo: ")
            todos[number] = new_todo

        case 'complete':
            number = int(input("Number of the todo to complete: "))
            number = number - 1
            todos.pop(number)

        case "exit":
            break

print("Bye")