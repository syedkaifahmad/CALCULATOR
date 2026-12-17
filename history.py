import customtkinter as ctk

history = []

def add_history(expression):
    history.append(expression)

    if show_hist is not None and show_hist.winfo_exists():
        refresh_history()

show_hist = None

def history_screen(parent):
    global show_hist

    window = ctk.CTkToplevel(parent)
    window.title("Calculator History")
    window.geometry("500x500")

    def close_window():
        global show_hist
        show_hist = None
        window.destroy()

    window.protocol("WM_DELETE_WINDOW", close_window)

    def clear_history():
        history.clear()
        refresh_history()

    show_hist = ctk.CTkScrollableFrame(
        window,
        width=350,
        height=400
    )
    show_hist.pack(fill='both', expand=True)

    cl = ctk.CTkButton(
        window,
        text="clear",
        fg_color='white',
        text_color="black",
        corner_radius=10,
        width=10,
        command=clear_history
    )
    cl.pack()

    refresh_history()

def refresh_history():

    # Remove previous labels
    for widget in show_hist.winfo_children():
        widget.destroy()

    # Recreate labels
    for expression in history:

        label = ctk.CTkLabel(
            show_hist,
            text=expression,
            font=("Arial", 16),
            anchor="w"
        )

        label.pack(fill="x", padx=10, pady=5)



    