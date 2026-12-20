"Работа с двумерными массивами с использованием библиотеки NumPy"
import numpy as np


def show_menu():
    """Выводит главное меню программы."""

    print("-----ГЛАВНОЕ МЕНЮ-----")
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
                while True:
                    try:
                        array[i, j] = int(
                            input(f"Введите элемент [{i}][{j}]: "))
                        break
                    except ValueError:
                        print("Ошибка. Введите целое число")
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


def show_functions_menu():
    """Выводит меню доступных функций."""

    print("-----ФУНКЦИИ-----")
    print("1. Произведение элементов ниже главной диагонали")
    print("2. Номера строк, содержащих число 10")
    print("3. Поменять местами первую и последнюю строки")
    print("4. Строка с наибольшей суммой элементов")
    print("5. Минимум среди максимальных элементов строк")
    print("6. Назад")


def product_below_diagonal(array):
    """Вычисляет произведение элементов ниже главной диагонали."""

    product = 1
    found = False

    for i in range(array.shape[0]):
        for j in range(array.shape[1]):
            if i > j:
                product *= array[i, j]
                found = True

    if found:
        print("Произведение элементов ниже главной диагонали:", product)
    else:
        print("Ниже главной диагонали нет элементов.")


def rows_with_ten(array):
    """Выводит номера строк, содержащих число 10."""

    found = False

    for i in range(array.shape[0]):
        if 10 in array[i]:
            print(f"Строка {i + 1}")
            found = True

    if not found:
        print("Число 10 не найдено.")


def swap_first_last_rows(array):
    """Меняет местами первую и последнюю строки массива."""

    if array.shape[0] < 2:
        print("В массиве должна быть минимум две строки.")
    else:
        array[[0, -1]] = array[[-1, 0]]

        print("Первая и последняя строки поменялись местами.")
        print(array)


def row_with_max_sum(array):
    """Находит строку с наибольшей суммой элементов."""

    row_sums = np.sum(array, axis=1)

    index = np.argmax(row_sums)

    print("Номер строки:", index + 1)
    print("Сумма элементов:", row_sums[index])


def min_of_row_maxima(array):
    """Находит минимум среди максимальных элементов строк."""

    row_maxima = np.max(array, axis=1)

    row_index = np.argmin(row_maxima)

    value = row_maxima[row_index]

    col_index = np.argmax(array[row_index])

    print("Минимум среди максимальных элементов:", value)
    print("Номер строки:", row_index + 1)
    print("Номер столбца:", col_index + 1)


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
            if array is not None:
                while True:
                    show_functions_menu()
                    function_choice = input("Выберите функцию: ")

                    if function_choice == "1":
                        product_below_diagonal(array)

                    elif function_choice == "2":
                        rows_with_ten(array)

                    elif function_choice == "3":
                        swap_first_last_rows(array)

                    elif function_choice == "4":
                        row_with_max_sum(array)

                    elif function_choice == "5":
                        min_of_row_maxima(array)

                    elif function_choice == "6":
                        break

                    else:
                        print("Ошибка! Выберите пункт от 1 до 6.")
            else:
                print("Сначала создайте массив!")

        elif choice == "5":
            print("Программа завершена.")
            break

        else:
            print("Ошибка. Выберите пункт от 1 до 5.")


if __name__ == "__main__":
    main()
