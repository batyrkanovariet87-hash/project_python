# ===== Task Manager =====

# Задача кошуу функциясы
def add_task(tasks):
    task = input("Введите текст задачи: ")
    tasks.append(task)
    print("Задача добавлена")


# Задачаларды көрсөтүү функциясы
def show_tasks(tasks):
    if len(tasks) == 0:
        print("Список задач пуст")
    else:
        print("Список задач:")
        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]}")


# Задачаны өчүрүү функциясы (try/except жок)
def delete_task(tasks):
    if len(tasks) == 0:
        print("Список задач пуст")
        return

    show_tasks(tasks)

    number = input("Введите номер задачи для удаления: ")

    # Сан экенин текшеребиз
    if number.isdigit():   # Эгер цифра болсо
        number = int(number)

        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            print("Задача удалена")
        else:
            print("Задачи с таким номером не существует")
    else:
        print("Введите корректный номер")


# Негизги программа
def main():
    tasks = []

    while True:
        print("\n1 - Добавить задачу")
        print("2 - Показать задачи")
        print("3 - Удалить задачу")
        print("4 - Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Программа завершена")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


main()