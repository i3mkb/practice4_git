import numpy as np


def show_menu():
    """Выводит главное меню программы."""

    print("ГЛАВНОЕ МЕНЮ. (Выберите цифру)")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")


def main():
    """Главная функция программы."""

    while True:
        show_menu()

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            print("Вы выбрали ввод размера массива")

        elif choice == "2":
            print("Вы выбрали создание массива")

        elif choice == "3":
            print("Вы выбрали просмотр массива")

        elif choice == "4":
            print("Вы выбрали выполнение функций")

        elif choice == "5":
            print("Программа завершена.")
            break

        else:
            print("Ошибка! Выберите пункт от 1 до 5.")


if __name__ == "__main__":
    main()