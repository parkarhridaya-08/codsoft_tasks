import tkinter as tk

window = tk.Tk()
window.title("Lowkey Math Calc")
window.geometry("360x600")
window.configure(bg="#FFF8F0")
window.resizable(False, False)

credit = tk.Label(
    window,
    text="© Hridaya Paresh Parkar",
    bg="#FFF8F0",
    fg="#3D3A43",
    font=("Avenir Next", 10)
)
credit.pack(side="bottom", pady=8)

expression_label = tk.Label(
    window,
    text="",
    anchor="e",
    font=("Avenir Next", 14),
    bg="#FFF8F0",
    fg="#777777",
    padx=20
)
display_frame = tk.Frame(window, bg="#FFFFFF")
display_frame.pack(fill="x", padx=20, pady=(4, 10))

expression_label = tk.Label(
    display_frame,
    text="",
    anchor="e",
    font=("Avenir Next", 14),
    bg="#FFFFFF",
    fg="#777777",
    padx=16
)
expression_label.pack(fill="x", pady=(12, 0))

screen = tk.Label(
    display_frame,
    text="0",
    anchor="e",
    font=("Avenir Next", 28, "bold"),
    bg="#FFFFFF",
    fg="#3D3A43",
    padx=16,
    pady=18
)
screen.pack(fill="x", pady=(0, 8))

button_frame = tk.Frame(window, bg="#FFF8F0")
button_frame.pack(fill="both", expand=True, padx=10, pady=5)

for column in range(4):
    button_frame.grid_columnconfigure(column, weight=1)

for row in range(5):
    button_frame.grid_rowconfigure(row, weight=1)

    first_number = None
    operator = None
    start_new_number = False
    expression_text = ""

def handle_button(value):
    global first_number, operator, start_new_number, expression_text

    current = screen.cget("text")

    if value == "AC":
        first_number = None
        operator = None
        start_new_number = False
        expression_text = ""
        expression_label.config(text="")
        screen.config(text="0")

    elif value == "⌫":
        if not start_new_number:
            if len(current) > 1:
                screen.config(text=current[:-1])
            else:
                screen.config(text="0")

            if expression_text:
                expression_label.config(
                    text=f"{expression_text} {screen.cget('text')}"
                )

    elif value.isdigit():
        if start_new_number:
            if operator is None:
                expression_text = ""
                expression_label.config(text="")
            screen.config(text=value)
            start_new_number = False
        elif current == "0":
            screen.config(text=value)
        else:
            screen.config(text=current + value)

        if expression_text:
            expression_label.config(
                text=f"{expression_text} {screen.cget('text')}"
            )

    elif value == ".":
        if start_new_number:
            if operator is None:
                expression_text = ""
                expression_label.config(text="")
            screen.config(text="0.")
            start_new_number = False
        elif "." not in current:
            screen.config(text=current + ".")

        if expression_text:
            expression_label.config(
                text=f"{expression_text} {screen.cget('text')}"
            )
            
    elif value in ("+/−", "+/-"):
        number = -float(current)

        if number.is_integer():
            display_value = str(int(number))
        else:
            display_value = str(round(number, 8))

        screen.config(text=display_value)

        if expression_text:
            expression_label.config(
                text=f"{expression_text} {display_value}"
            )

    elif value == "%":
        number = float(current) / 100

        if number.is_integer():
            display_value = str(int(number))
        else:
            display_value = str(round(number, 8))

        screen.config(text=display_value)

        if expression_text:
            expression_label.config(
                text=f"{expression_text} {display_value}"
            )
        else:
            expression_label.config(text=f"{current}%")
            

    elif value in ["+", "−", "×", "÷"]:
        first_number = float(current)
        operator = value
        expression_text = f"{current} {value}"
        expression_label.config(text=expression_text)
        start_new_number = True

    elif value == "=" and operator is not None:
        second_number = float(current)
        expression_label.config(text=f"{expression_text} {current} =")

        if operator == "+":
            result = first_number + second_number
        elif operator == "−":
            result = first_number - second_number
        elif operator == "×":
            result = first_number * second_number
        elif operator == "÷":
            if second_number == 0:
                screen.config(text="Cannot divide by 0")
                first_number = None
                operator = None
                start_new_number = True
                return
            result = first_number / second_number

        if result.is_integer():
            screen.config(text=str(int(result)))
        else:
            screen.config(text=str(round(result, 8)))

        first_number = None
        operator = None
        start_new_number = True


def make_round_button(text, row, column):
    button_canvas = tk.Canvas(
        button_frame,
        width=72,
        height=76,
        bg="#FFF8F0",
        highlightthickness=0
    )
    button_canvas.grid(row=row, column=column, padx=3, pady=3)

    is_operation = column == 3

    face_color = "#B8D9AE" if is_operation else "#DDEFD8"
    shadow_color = "#7FA875" if is_operation else "#91B887"
    outline_color = "#86B67C" if is_operation else "#A8D09F"
    pressed_color = "#A5CA9A" if is_operation else "#C6E5BE"

    button_canvas.create_oval(
        2, 11, 70, 67,
        fill=shadow_color,
        outline=shadow_color
    )

    face = button_canvas.create_oval(
        2, 4, 70, 60,
        fill=face_color,
        outline=outline_color,
        width=2
    )

    label = button_canvas.create_text(
        36, 32,
        text=text,
        fill="#3D3A43",
        font=("Avenir Next", 16, "bold")
    )

    def press_button(event):
        button_canvas.coords(face, 2, 11, 70, 67)
        button_canvas.coords(label, 36, 39)
        button_canvas.itemconfigure(
            face,
            fill=pressed_color,
            outline=shadow_color
        )

    def release_button(event):
        button_canvas.coords(face, 2, 4, 70, 60)
        button_canvas.coords(label, 36, 32)
        button_canvas.itemconfigure(
            face,
            fill=face_color,
            outline=outline_color
        )








        handle_button(text)

    button_canvas.bind("<ButtonPress-1>", press_button)
    button_canvas.bind("<ButtonRelease-1>", release_button)



buttons = [
    ("⌫", 0, 0), ("AC", 0, 1), ("%", 0, 2), ("÷", 0, 3),
    ("7", 1, 0),  ("8", 1, 1),  ("9", 1, 2),  ("×", 1, 3),
    ("4", 2, 0),  ("5", 2, 1),  ("6", 2, 2),  ("−", 2, 3),
    ("1", 3, 0),  ("2", 3, 1),  ("3", 3, 2),  ("+", 3, 3),
    ("+/−", 4, 0), ("0", 4, 1), (".", 4, 2), ("=", 4, 3),
]

for text, row, column in buttons:
    make_round_button(text, row, column)

window.mainloop()
