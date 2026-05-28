from datetime import date
from tkinter import Tk, Label

def load_and_display():
    for widget in root.winfo_children():
        if widget != root:
            widget.destroy()
    
    try:
        with open('tasks.txt', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and '|' in line:
                    date_str, name = line.split('|')
                    y, m, d = map(int, date_str.split('-'))
                    task_date = date(y, m, d)
                    today = date.today()
                    delta = (task_date - today).days
                    
                    if delta < 0:
                        Label(root, text=f"Прошло {-delta} дней от {name}", fg="red").pack()
                    elif delta == 0:
                        Label(root, text=f"Прямо щас происходит {name}", fg="orange").pack()
                    else:
                        Label(root, text=f"Осталось {delta} дней до {name}", fg="green").pack()
    except:
        Label(root, text="Ошибка: файл tasks.txt не найден", fg="red").pack()

root = Tk()
root.title("Планировщик")
root.geometry("500x400")

load_and_display()
root.mainloop()
