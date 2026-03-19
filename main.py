import tkinter as tk
import openai



def ai_calculate(prompt):
    try:
        
        expression = prompt.replace(" ", "")

        if "+" in expression:
            a, b = expression.split("+")
            return str(float(a) + float(b))
        elif "-" in expression:
            a, b = expression.split("-")
            return str(float(a) - float(b))
        elif "*" in expression:
            a, b = expression.split("*")
            return str(float(a) * float(b))
        elif "/" in expression:
            a, b = expression.split("/")
            return str(float(a) / float(b))
        else:
            return "Error: Invalid input"
    except:
        return "Error"

def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + value)


def calculate():
    try:
        expression = entry.get()
        if "+" in expression:
            a, b = expression.split("+")
            result = float(a) + float(b)
        elif "-" in expression:
            a, b = expression.split("-")
            result = float(a) - float(b)
        elif "*" in expression:
            a, b = expression.split("*")
            result = float(a) * float(b)
        elif "/" in expression:
            a, b = expression.split("/")
            result = float(a) / float(b)
        else:
            result = "Error"
        entry.delete(0, tk.END)
        entry.insert(0, result)
        history_list.insert(tk.END, f"{expression} = {result}")
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
        history_list.insert(tk.END, f"{expression} = Error")



def clear():
    entry.delete(0, tk.END)


def use_ai():
    user_input = entry.get()
    result = ai_calculate(user_input)
    entry.delete(0, tk.END)
    entry.insert(0, result)
    history_list.insert(tk.END, f"{user_input} = {result}")



root = tk.Tk()
root.title("Calculator")
root.configure(bg="#1e272e")

entry = tk.Entry(root, width=20, font=("Arial", 20))
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)
entry.configure(bg="#000000", fg="white", insertbackground="white")
history_list = tk.Listbox(root, width=30, height=10, bg="#000000", fg="white", font=("Arial", 12))
history_list.grid(row=0, column=4, rowspan=7, padx=10, pady=10)


buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]


for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(
            root,
            text=text,
            width=5,
            height=2,
            font=("Arial", 14, "bold"),
            bg="#e67e22",
            fg="white",
            borderwidth=0,
            command=calculate
        )
    else:
        btn = tk.Button(
            root,
            text=text,
            width=5,
            height=2,
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="white",
            activebackground="#34495e",
            activeforeground="white",
            borderwidth=0,
            command=lambda t=text: click(t)
        )
    btn.grid(row=row, column=col, padx=5, pady=5)

# AI button
ai_btn = tk.Button(
    root,
    text="AI",
    width=22,
    height=2,
    font=("Arial", 14, "bold"),
    bg="#9b59b6",
    fg="white",
    borderwidth=0,
    command=use_ai
)
ai_btn.grid(row=5, column=0, columnspan=4, padx=5, pady=5)

# clear button
clear_btn = tk.Button(
    root,
    text="C",
    width=22,
    height=2,
    font=("Arial", 14, "bold"),
    bg="#e74c3c",
    fg="white",
    borderwidth=0,
    command=clear
)
clear_btn.grid(row=6, column=0, columnspan=4, padx=5, pady=5)

root.mainloop()