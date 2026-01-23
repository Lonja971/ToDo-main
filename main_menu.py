import sys

def main_menu():
    print(f"\nЩо ви хочете зробити?")
    print("1. ХЩЗ")
    print("2. Вийти")
    action = input("> ")

    if action == "change":
        pass
        #chage("change") # майб функція для зміни вікна
    elif action == "exit":
        sys.exit()