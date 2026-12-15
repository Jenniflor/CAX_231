numbers = []

while True:
    choice_menu = input(
        "\nSelect an option:\n"
        "(a) Add a number\n"
        "(b) Remove a number by index\n"
        "(c) Display the list\n"
        "(d) Quit\n"
        "Your choice: "
    ).strip().lower()

    if choice_menu in ("a", "add"):
        try:
            num_to_add = int(input("Enter a number to add to the list: "))
            numbers.append(num_to_add)
            print(f"{num_to_add} has been added to the list.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

    elif choice_menu in ("b", "remove"):
        try:
            index_to_remove = int(input("Enter the index of the number to remove: "))
            removed_num = numbers.pop(index_to_remove)
            print(f"{removed_num} at index {index_to_remove} has been removed from the list.")
        except ValueError:
            print("Invalid input. Please enter a valid integer for the index.")
        except IndexError:
            print("Index out of range. Please enter an index that exists in the list.")

    elif choice_menu in ("c", "display"):
        print("Numbers in the list:", numbers)

    elif choice_menu in ("d", "quit"):
        print("Sayonara!")
        break

    else:
        print("Invalid option. Please select a, b, c, or d.")