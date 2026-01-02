def get_todos():
    with open('todos.txt', 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local

while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo = user_action[4:]

        todos = get_todos()

        todos.append(todo + '\n')

        with open('todos.txt','w') as file:
            file.writelines(todos)

    elif user_action.startswith("show"):
        todos = get_todos()

        for index, item in enumerate(todos):
            item = item.strip('\n')
            show_list = f"{index + 1}. {item}"
            print(show_list)

    elif user_action.startswith("edit"):
        try:
            edit_number = int(user_action[5:])
            edit_number = edit_number - 1

            todos = get_todos()

            new_todo = input("Enter new Todo: ")
            todos[edit_number] = new_todo + '\n'
            with open('todos.txt','w') as file:
                file.writelines(todos)
        except ValueError:
            print("Your command is not valid")
            continue

    elif user_action.startswith("complete"):
        try:
            complete_number = int(user_action[9:])

            todos = get_todos()

            index = complete_number - 1
            todo_to_removed = todos[index].strip('\n')
            todos.pop(index)
            with open('todos.txt','w') as file:
                file.writelines(todos)

            message = f"Todo {todo_to_removed} was removed from the list"
            print(message)
        except IndexError:
            print("There is not item with that number")
            continue

    elif user_action.startswith("exit"):
        break

    else:
        print("Command is not valid!")

print("Bye")