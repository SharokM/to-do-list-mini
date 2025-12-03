todo_list = []
done = False

print("Type 'done' at any time to exit")

while not done:
    new_thing_to_do = input("add new task to to-do list: ")
    if new_thing_to_do == 'done':
        done = True
    else:
        todo_list.append(new_thing_to_do)
        print(f"'{new_thing_to_do}' added to your to-do list.")