import numpy as np


def show_menu():
    """Выводит главное меню программы."""

    print("ГЛАВНОЕ МЕНЮ. (Выберите цифру)")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")

def create_array(rows, cols):
    """Создаёт двумерный массив вручную или автоматически."""

    print("СОЗДАНИЕ МАССИВА")
    print("1. Заполнить массив вручную")
    print("2. Заполнить массив автоматически")
    print("3. Назад")

    choice = input("Выберите способ создания: ")

    if choice == "1":
        array = np.zeros((rows, cols), dtype=int)

        for i in range(rows):
            for j in range(cols):
                array[i, j] = int(input(f"Введите элемент [{i}][{j}]: "))

        return array

    elif choice == "2":
        array = np.random.randint(0, 101, size=(rows, cols))
        print("Массив успешно создан")
        return array

    elif choice == "3":
        return None

    else:
        print("Ошибка. Такого пункта нет.")
        return None

def show_array(array):
    """Выводит двумерный массив на экран."""

    if array is None:
        print("Сначала создайте массив")
    else:
        print("Ваш массив:")
        print(array)
def main():
    """Главная функция программы."""

    rows = 0
    cols = 0
    array = None

    while True:
        show_menu()

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            try:
                rows = int(input("Введите количество строк: "))
                cols = int(input("Введите количество столбцов: "))

                if rows > 0 and cols > 0:
                    print("Размер массива успешно сохранён")
                    print(f"Количество строк: {rows}")
                    print(f"Количество столбцов: {cols}")
                else:
                    print("Ошибка. Размеры должны быть положительными.")
                    rows = 0
                    cols = 0

            except ValueError:
                print("Ошибка. Введите целые числа.")
                rows = 0
                cols = 0

        elif choice == "2":
            if rows > 0 and cols > 0:
                new_array = create_array(rows, cols)

                if new_array is not None:
                    array = new_array
            else:
                print("Сначала задайте размеры массива")

        elif choice == "3":
            show_array(array)

        elif choice == "4":
            print("Вы выбрали выполнение функций")

        elif choice == "5":
            print("Программа завершена.")
            break

        else:
            print("Ошибка. Выберите пункт от 1 до 5.")

if __name__ == "__main__":
    main()