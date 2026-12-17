import customtkinter as ctk
import calculator_logic
import sci_logic
import history
import random


root = ctk.CTk()
root.title("CALCULATOR")
root.geometry("500x500")

buttons =[
            ["cut","AC","%","/"],
            ["1","2","3","*"],
            ["4","5","6","-"],
            ["7","8","9","+"],
            ["0",".","=","()"]
        ]

buttons_fx =[
            ["x^2","x^3","cosh","tanh"],
            ["asin","acos","atan","sinh"],
            ["sqrt","cubert","y-rt-x","^"],
            ["pi","Log10","ln","10^x"],
            ["e","sin","cos","tan"],
            ["Rand","x!","x^y",","],
            ["cut","AC","%","/"],
            ["1","2","3","*"],
            ["4","5","6","-"],
            ["7","8","9","+"],
            ["0",".","=","()"]
        ]

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

equation = ctk.StringVar(value="")

mislan = ctk.CTkFrame(root,corner_radius=20)
mislan.pack(fill='x')

display_frame = ctk.CTkScrollableFrame(
    root,
    orientation="horizontal",
    height=80,
    width=480
)

display_frame.pack(padx=15, fill="x")

display= ctk.CTkLabel(
    display_frame,
    text_color="white",
    textvariable=equation,
    font=("Arial", 25,"bold")
)

display.pack(anchor="center",fill='x')



num_pad = ctk.CTkFrame(root,
                       height=380,
                       width=480,
                       fg_color="grey",
                       corner_radius=20
                       )
num_pad.pack(pady=10,expand=True,fill="both")
num_pad.pack_propagate(False)


def button_clicked(value):

    if value == "AC":
        equation.set("")

    elif value == "()":
        expression = equation.get()

        if expression.count("(") == expression.count(")"):
            equation.set(expression + "(")
        else:
            equation.set(expression + ")")

    elif value == "cut":
        equation.set(equation.get()[:-1])

    elif value == "=":

        try:

            if sci_mode:
                expression = equation.get()
                answer = sci_logic.calculate(expression)
                formatted_ans = sci_logic.format_result(answer)
                history.add_history(f"{expression} = {formatted_ans}")
                equation.set(formatted_ans)
                

            else:
                expression = equation.get()
                answer = calculator_logic.calculate(expression)
                formatted_ans = calculator_logic.format_result(answer)
                history.add_history(f"{expression} = {formatted_ans}")
                equation.set(formatted_ans)

        except(ValueError,ZeroDivisionError,TypeError):

            equation.set("Error")

    elif value in ("x^2","x^3"):

        try:
            expression = equation.get()

            answer = sci_logic.calculate(expression)

            if value == "x^2":
                answer = answer ** 2

            elif value == "x^3":
                answer = answer ** 3
            equation.set(sci_logic.format_result(answer))

        except(ZeroDivisionError,ValueError,TypeError,OverflowError):
            equation.set("Error")

    elif value in ("sqrt", "cubert", "y-rt-x", "sin", "cos", "tan",
                   "sinh", "cosh", "tanh","asin","acos","atan", "ln", "Log10",
                   "e^x", "10^x","x^y"):

        functions = {
            "sqrt": "sqrt(",
            "cbrt": "cbrt(",
            "y-rt-x": "yroot(",
            "sin": "sin(",
            "cos": "cos(",
            "tan": "tan(",
            "sinh": "sinh(",
            "cosh": "cosh(",
            "tanh": "tanh(",
            "ln": "ln(",
            "Log10": "log(",
            "e^x": "e^(",
            "10^x": "10^(",
            "x^y": "^(",
            "asin": "asin(", 
            "acos": "acos(",
            "atan": "atan(",
        }

        equation.set(equation.get() + functions[value])


    elif value == "x!":
        equation.set(equation.get() + "!")
    elif value == "Rand":
        equation.set(equation.get() + str(random.randint(1,100)))
    else:
        equation.set(equation.get() + value)

def keyboard_input(event):

    key = event.keysym

    if key in "0123456789":
        button_clicked(key)

    elif key in ["+", "-", "*", "/", ".", "(", ")",","]:
        button_clicked(key)

    elif key == "Return":
        button_clicked("=")

    elif key == "BackSpace":
        button_clicked("cut")

    elif key == "Delete":
        button_clicked("AC")

button_colors = {
    "numbers": "#343638",
    "operators": "#2878B5",
    "special": "#C0392B",
    "equal": "#229954",
    "scientific": "#7652A8",
    "constants": "#168C83"
}

def get_button_color(value):

    if value.isdigit() or value == ".":
        return button_colors["numbers"]

    elif value in ["+", "-", "*", "/", "%",","]:
        return button_colors["operators"]

    elif value in ["AC", "cut"]:
        return button_colors["special"]

    elif value == "=":
        return button_colors["equal"]

    elif value in ["pi", "Rand","e"]:
        return button_colors["constants"]

    else:
        return button_colors["scientific"]
        
def create_button(layout):

    for col in range(len(layout)):
        num_pad.grid_columnconfigure(col, weight=1)

    # Make all 5 rows expand equally
    for row in range(10):
        num_pad.grid_rowconfigure(row, weight=1 if row < len(layout) else 0)


    for widget in num_pad.winfo_children():
        widget.destroy()


    for row in range(len(layout)):

        for col in range(4):

            value = layout[row][col]
            btn = ctk.CTkButton(num_pad,
                                text=value,
                                command=lambda v=value:button_clicked(v),
                                corner_radius=20,
                                fg_color=get_button_color(value),
                                hover_color="#555555"
                                )
            btn.grid(row=row,
                    column=col,
                    padx=5,
                    pady=5,
                    sticky='nsew'
                    )


create_button(buttons)

sci_mode = False

def toggel_sci():

    global sci_mode
    sci_mode = not sci_mode

    if sci_mode:
        create_button(buttons_fx)
        sc_cal.configure(fg_color="green")
    else:
        create_button(buttons)
        sc_cal.configure(fg_color=("red"))


sc_cal = ctk.CTkButton(mislan,text="f(x)",fg_color="red",font=('Arial',16,'italic'),corner_radius=10,width=10,command=toggel_sci)
sc_cal.pack(padx=15, side='right')
sc_cal.pack_propagate(False)

hist = ctk.CTkButton(mislan,text="Hist",
                     font=('Arial',16,'italic'),
                     corner_radius=10,
                     width=10,
                     command=lambda: history.history_screen(root)
                     )
hist.pack(padx=15 ,side='left')

root.bind("<Key>",keyboard_input)
root.bind("<Escape>",lambda event:root.destroy())
root.mainloop()
