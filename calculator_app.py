from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Calculator App")
root.geometry("400x400")

def calculator_app():

    try:
        p = float(entry_principal.get())
        r = float(entry_rate.get())
        t = float(entry_time.get())

       
        si = (p * r * t) / 100

       
        amount = p * (1 + r / 100) ** t
        ci = amount - p

        result_label.config(
            text=f"Simple Interest: {si:.2f}\nCompound Interest: {ci:.2f}"
        )

    except ValueError:
        messagebox.showerror("error","please enter valid number ")

title_label = Label(root, text="Calculator app", font = ("Arial",16))
title_label.pack(pady=10)


Label(root,text ="enter princepal").pack()
entry_principal = Entry(root)
entry_principal.pack(pady=10)

Label(root, text="enter  rate").pack()
entry_rate = Entry(root)
entry_rate.pack(pady=10)

Label(root, text="enter time").pack()
entry_time = Entry(root)
entry_time.pack(pady=10)

calc_button = Button(root,text="calculate", command=calculator_app)
calc_button.pack(pady=10)

result_label = Label(root, text="", font=("arial",12))
result_label.pack()

root.mainloop()