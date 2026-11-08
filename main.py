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

    rows = 0
    cols = 0

    while True:
        show_menu()

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            try:
                rows = int(input("Введите количество строк: "))
                cols = int(input("Введите количество столбцов: "))

                if rows > 0 and cols > 0:
                    print("Размер массива успешно сохранён!")
                    print(f"Количество строк: {rows}")
                    print(f"Количество столбцов: {cols}")
                else:
                    print("Ошибка! Размеры должны быть положительными.")
                    rows = 0
                    cols = 0

            except ValueError:
                print("Ошибка! Введите целые числа.")
                rows = 0
                cols = 0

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