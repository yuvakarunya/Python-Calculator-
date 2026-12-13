
from tkinter import *

expression = ""

def show():
    screen.delete(0, END)
    screen.insert(END, expression)


def add(value):
    global expression
    expression += value
    show()


def clear():
    global expression
    expression = ""
    show()


def delete():
    global expression
    expression = expression[:-1]
    show()


def percent():
    global expression

    if expression and expression[-1].isdigit():
        expression += "/100"
        show()


def change_sign():
    global expression

    if not expression:
        expression = "-"
    elif expression[-1].isdigit():
        start = len(expression) - 1

        while start > 0 and (expression[start - 1].isdigit() or expression[start - 1] == "."):
            start -= 1

        if start > 0 and expression[start - 1] == "-":
            if start == 1 or expression[start - 2] in "+-*/(":
                expression = expression[:start - 1] + expression[start:]
            else:
                expression = expression[:start] + "-" + expression[start:]
        else:
            expression = expression[:start] + "-" + expression[start:]

    show()


def result():
    global expression

    try:
        answer = eval(expression)

        if answer == int(answer):
            answer = int(answer)

        expression = str(answer)
        show()

    except ZeroDivisionError:
        screen.delete(0, END)
        screen.insert(END, "Cannot divide by zero")
        expression = ""

    except:
        screen.delete(0, END)
        screen.insert(END, "Error")
        expression = ""


def button_click(value):

    if value == "C":
        clear()

    elif value == "⌫":
        delete()

    elif value == "%":
        percent()

    elif value == "±":
        change_sign()

    elif value == "=":
        result()

    elif value == "÷":
        add("/")

    elif value == "×":
        add("*")

    elif value == "−":
        add("-")

    elif value == "xⁿ":
        add("**")

    else:
        add(value)


def keyboard(event):
    key = event.char

    if key in "0123456789.+-*/()":
        add(key)

    elif event.keysym == "Return":
        result()

    elif event.keysym == "BackSpace":
        delete()

    elif event.keysym == "Escape":
        clear()


root = Tk()
root.title("Calculator")
root.geometry("310x430")
root.resizable(False, False)
root.configure(bg="#111111")


screen = Entry(
    root,
    font=("Arial", 23),
    bg="#222222",
    fg="white",
    insertbackground="white",
    justify="right",
    bd=0
)

screen.pack(fill="x", padx=12, pady=(18, 14), ipady=14)


frame = Frame(root, bg="#111111")
frame.pack(expand=True, fill="both", padx=10, pady=5)


orange = "#ff8c00"
grey = "#292929"

buttons = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "+"],
    ["±", "0", ".", "xⁿ"],
    ["(", ")", "="]
]


for r in range(6):
    frame.rowconfigure(r, weight=1)

for c in range(4):
    frame.columnconfigure(c, weight=1)


for r, row in enumerate(buttons):
    for c, value in enumerate(row):

        color = orange if value in ["÷", "×", "−", "+", "xⁿ", "="] else grey

        btn = Button(
            frame,
            text=value,
            font=("Arial", 15, "bold"),
            bg=color,
            fg="white",
            activebackground="#ffad33",
            activeforeground="black",
            bd=0,
            command=lambda v=value: button_click(v)
        )

        if value == "=":
            btn.grid(row=r, column=c, columnspan=2, sticky="nsew", padx=4, pady=4)
        else:
            btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)


root.bind("<Key>", keyboard)

root.mainloop()
