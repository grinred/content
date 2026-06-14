import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()


def open_file():
    file_path = filedialog.askopenfilename(
        title="Виберіть excel файл з часовими проміжками ",
        filetypes=(("Текстовые файлы", "*.xlsx"), ("Все файлы", "*.*"))
    )

    # Проверяем, выбрал ли пользователь файл
    if file_path:
        return str(file_path)
    else:
        print("Выбор отменен")
