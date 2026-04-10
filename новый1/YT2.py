# Тапшырмаларды сактоо үчүн тизме (List)
tasks = []


def show_menu():
    print("\n--- Task Manager Менюсу ---")
    print("1 - Тапшырма кошуу")
    print("2 - Тапшырмаларды көрүү")
    print("3 - Тапшырманы өчүрүү")
    print("4 - Чыгуу")


def main():
    # Программа токтобошу үчүн чексиз цикл (While loop)
    while True:
        show_menu()

        # Колдонуучудан маалымат алуу (Input)
        choice = input("\nТандооңузду жазыңыз (1-4): ")

        # Шарттуу операторлор (If / Elif / Else)
        if choice == '1':
            new_task = input("Жаңы тапшырманы жазыңыз: ")
            tasks.append(new_task)  # Тизмеге кошуу
            print("Тапшырма ийгиликтүү кошулду!")

        elif choice == '2':
            print("\nСиздин тапшырмаларыңыз:")
            if not tasks:
                print("Тизме бош.")
            else:
                # Тизмени номерлеп чыгаруу
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == '3':
            if not tasks:
                print("Өчүрө турган тапшырма жок.")
            else:
                # Тизмедеги тапшырманы номери боюнча өчүрүү
                try:
                    num = int(input("Өчүрө турган тапшырманын номерин жазыңыз: "))
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num - 1)
                        print(f"'{removed}' тапшырмасы тизмеден өчүрүлдү.")
                    else:
                        print("Мындай номердеги тапшырма жок.")
                except ValueError:
                    print("Сураныч, сан менен жазыңыз.")

        elif choice == '4':
            print("Программа аяктады. Көрүшкөнчө!")
            break  # Циклди токтотуу

        else:
            print("Ката! Сураныч, 1ден 4кө чейинки санды тандаңыз.")



