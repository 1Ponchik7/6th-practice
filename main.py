import numpy as np

def input_dimensions(state):
    """Ввод размера массива"""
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