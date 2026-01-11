import os
os.system('taskmgr')
os.system('appwiz.cpl')

import tkinter as tk
from tkinter import ttk

def create_virtual_keyboard():
    # Создаём главное окно
    root = tk.Tk()
    root.title("Виртуальная клавиатура")
    root.geometry("600x300")
    root.resizable(False, False)

    # Текстовое поле для ввода
    text_area = tk.Text(root, height=4, width=70, font=("Arial", 12))
    text_area.pack(pady=10, padx=10, fill=tk.X)

    # Рамка для клавиш
    keys_frame = ttk.Frame(root)
    keys_frame.pack(padx=10, pady=5)

    # Раскладка (упрощённая)
    layout = [
        ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '←'],
        ['q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p', '\\'],
        ['a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l', ';', "'"],
        ['z', 'x', 'c', 'v', 'b', 'n', 'm', ',', '.', '/', 'Space'],
        ['Tab', 'Caps', 'Shift', 'Ctrl', 'Alt', 'Win', 'AltGr', 'Menu', 'Esc', 'Enter']
    ]

    # Функция обработки нажатия
    def on_key_press(key):
        if key == '←':  # Удаление символа
            text_area.delete('end-2c', 'end')
        elif key == 'Space':
            text_area.insert(tk.END, ' ')
        elif key == 'Enter':
            text_area.insert(tk.END, '\n')
        else:
            text_area.insert(tk.END, key)

    # Создаём кнопки
    for row in layout:
        row_frame = ttk.Frame(keys_frame)
        row_frame.pack(side=tk.TOP, pady=2)
        for key in row:
            btn = ttk.Button(
                row_frame,
                text=key,
                width=6,
                command=lambda k=key: on_key_press(k)
            )
            btn.pack(side=tk.LEFT, padx=2, pady=2)

    # Кнопка закрытия
    close_btn = ttk.Button(root, text="Закрыть", command=root.destroy)
    close_btn.pack(pady=10)

    # Запускаем цикл обработки событий
    root.mainloop()

# Запуск клавиатуры
if __name__ == "__main__":
    create_virtual_keyboard()
os.system('start windowsdefender:')

