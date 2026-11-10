import numpy as np

def input_dimensions(state):
    """ввод размера массива"""
    try:
        rows = int(input("Введите кол-во строк массива:")).strip()
        cols = int(input("Введите кол-во столбцов массива:")).strip()
        if rows <= 0 or cols <= 0:
            print("Ошибка: размеры масства должны быть положительными")
            return
        state["rows"] = rows
        state["cols"] = cols
        state["array"] = None
        print(f"Размер массива: {rows} строк на {cols} столбцов")
    except ValueError:
        print("Ошибка: введите целое число")


def create_manually(rows, cols):
    """ручной ввод"""
    arr = np.zeros((rows, cols), dtype = int)
    print(f"\nЗаполнение массива {rows} на {cols} вручную:")
    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    val = int(input(f"Введите элемент с индексом [{i}][{j}]:"))
                    arr[i, j] = val
                    break
                except ValueError:
                    print("Ошибка: введите целое число")
    return arr


def create_auto(rows, cols):
    """Автоматическое заполнение"""
    return np.random.radnint(0, 101, size=(rows, cols))


def create_array_menu(state):
    """меню создания массива"""
    if state["rows"] <= 0 or state["cols"] <= 0:
        print("Перед заполнением задайте размеры массива")
        return

    while True:
        print("\n Заполнение массива")
        print("1) Вручную")
        print("2) Автоматически")
        print("3) Назад")
        choice = int(input("Выберите действие (1-3): ")).strip()

        if choice == "1":
            state["array"] = create_manually(state["rows"], state["cols"])
            print("Массив успешно заполнен вручную")
            break
        if choice == "2":
            state["array"] = create_auto(state["rows"], state["cols"])
            print("Массив успешно заполнен автоматически")
            break
        if choice == "3":
            break
        print("Ошибка: выберите действие от 1 до 3")
        

def view_array(state):
    """просмотр массива"""
    if state["array"] is None:
        print("Перед просмотром создайте массив")
    else:
        print("\nТекущий массив:")
        print(state["array"])


def task_one(arr):
    """1 задание: вывод индексов отрицательных элементов"""
    ind = np.argwhere(arr < 0)
    if ind.size == 0:
        print("Отрицательные элементы отсутствуют")
        return
    print("Индексы отрицательных элементов:")
    for i, j in ind:
        print(f"Строка {i}, столбец {j} (индекс: [{i}][{j}])")


def task_two(arr):
    """2 задание: вывод элементов, кратных 5, и их индексов"""
    ind = np.argwhere(arr % 5 == 0)
    if ind.size == 0:
        print("Элементы, кратные 5, отсутствуют")
        return
    print("Элементы, кратные 5, и их индексы:")
    for i, j in ind:
        print(f"Элемент: {arr[i, j]}, индекс: [{i}][{j}]")


def task_three(arr):
    """3 задание: найти кол-во положительных элементов массива, расположенных выше главной диагонали"""
    rows, cols = arr.shape
    k = sum(1 for i in range(rows) for j in range(i + 1, cols) if arr[i, j] > 0)
    print(f"Количество положительных элементов массива, расположенных выше главной диагонали: {k}")


def task_four(arr):
    """4 задание: поменять местами первый и последний столбцы"""
    rows, cols = arr.shape
    if cols < 2:
        print("Ошибка: в массиве меньше двух столбцов")
        return
    for i in range(rows):
        temp = arr[i, 0]
        arr[i, 0] = arr[i, cols -1]
        arr[i, cols - 1] = temp
    print("Первый и последний столбцы поменялись местами. Новый массив:")
    print(arr)


def task_five(arr):
    """5 задание: сумма положительных элементов в строках без 0 внутри"""
    arr_no_zeros = [row for row in arr if not np.any(row == 0)]
    summ = sum(int(np.sum(row[row > 0])) for row in arr_no_zeros)
    print(f"Cумма положительных элементов в строках без 0 внутри: {summ}")

    