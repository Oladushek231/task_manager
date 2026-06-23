menu_pattern = """
1. Показать задачи
2. Добавить задачу (название, дедлайн, приоритет high/medium/low)
3. Удалить задачу по ID
4. Выход
"""
import json
import os
from collections import defaultdict
import sys


# ===≠====== вспомогательные
# показать все задачи
def show_all(sorted_setting="id"):
    # если файла нет, то создаем
    if not os.path.exists("tasks.json"):
        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump([], file)
    # смотрим все задачи и выводим каждую отформатированно
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)
        if tasks:
            print("Задачи: ")
            for num, task in enumerate(
                sorted(tasks, key=lambda x: x[sorted_setting]), 1
            ):
                print(f"""{num}.
            ID: {task['id']},
            Название: {task['title']},
            Дедлайн: {task["deadline"]},
            Приоритет: {task["priority"]},
            Статус: {task["status"]}
            -----------------------------
            """)
    # ждем, пока пользователь не захочет вернуться


def return_main_menu():
    print("Нажмите Enter, чтобы вернуться в меню ")
    input()


# ======================
# Плашка главного меню
def main_menu():
    print(menu_pattern)
    num = input()
    if num.isdigit() and 1 <= int(num) <= 4:
        return True, int(num)
    return False, None


def show_task():
    sort_options = {
        "1": "id",
        "2": "title",
        "3": "deadline",
        "4": "priority",
        "5": "status",
    }
    print("Сортируем по ")
    for key, value in sort_options.items():
        print(f"{key} - {value}")
    option = input("Выберите число: ")
    show_all(sort_options.get(option, "id"))

    return_main_menu()


# Добавление задачи
def add_task():
    # вводим нужные данные
    title = input("Введите название: ")
    deadline = input("Введите дедлайн: ")
    print("Выберите приоритет (или введите свой):")
    priority_default = {"1": "high", "2": "medium", "3": "low"}
    for key, value in priority_default.items():
        print(f"{key} - {value}")
    answer = input("Приоритет: ")
    priority = priority_default.get(answer, answer)
    print("Выберите статус: ")
    status_default = {"1": "active", "2": "close", "3": "frozen"}
    for key, value in status_default.items():
        print(f"{key} - {value}")
    answer = input("Статус: ")
    status = status_default.get(answer, answer)
    # создаем новый json
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)
        tasks_ids = {task["id"] for task in tasks}
        new_task = {
            "id": max(tasks_ids) + 1 if tasks_ids else 1,
            "title": title,
            "deadline": deadline,
            "priority": priority,
            "status": status,
        }
        tasks.append(new_task)
    # фиксируем результат
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)
        print(f"""Задача
         
            ID: {new_task['id']},
            Название: {new_task['title']},
            Дедлайн: {new_task["deadline"]},
            Приоритет: {new_task["priority"]},
            Статус: {new_task["status"]}
            
добавлена
            """)
    return None


# удаление задачи
def del_task():
    # Вывод списка задач
    while (answer := input("Показать список задач? y/n ").strip().lower()) not in {
        "y",
        "n",
    }:
        pass
    if answer == "y":
        show_all()
    # Выбираем ID для удаления
    while not (
        del_id := input("Введите ID (оьязательно число) задачи для удаления: ").strip()
    ).isdigit():
        pass
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)
        for num, task in enumerate(tasks):
            if task["id"] == int(del_id):
                print("Задача")
                print(f"""
                ID: {task['id']},
                Название: {task['title']},
                Дедлайн: {task["deadline"]},
                Приоритет: {task["priority"]},
                Статус: {task["status"]}
                
                """)
                while True:
                    answer = input("Вы уверены, что хотите ее удалить? y/n ")
                    if answer == "y":
                        del tasks[num]
                        with open("tasks.json", "w", encoding="utf-8") as file:
                            json.dump(tasks, file, ensure_ascii=False, indent=4)
                            print("Удалено")

                        return_main_menu()

                    elif answer == "n":
                        return None

        # если не y и не n, цикл продолжается
        else:
            print("Такого id нет\n")
        return_main_menu()


if __name__ == "__main__":
    working = {1: show_task, 2: add_task, 3: del_task, 4: sys.exit}
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        check, point = main_menu()
        os.system("cls" if os.name == "nt" else "clear")
        if check:
            working[point]()
