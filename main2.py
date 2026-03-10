from tkinter import *
import datetime

root = Tk()
root.title("Age Calculator")
root.geometry("500x250")

def apple():
    try:
        birthdate = datetime.datetime(
            int(YearVariable.get()),
            int(MonthVariable.get()),
            int(DayVariable.get())
        )

        today = datetime.datetime.now()
        age = today.year - birthdate.year

        # Adjust if birthday hasn't happened yet this year
        if (today.month, today.day) < (birthdate.month, birthdate.day):
            age -= 1

        result_label.config(text=f"{NameVariable.get()}, your age is {age} years old")

    except ValueError:
        result_label.config(text="Please enter valid numbers!")

# Labels
Label(root, text="Your Name").grid(row=1, column=1, padx=40, pady=5)
Label(root, text="Your Birth Year").grid(row=2, column=1, padx=40, pady=5)
Label(root, text="Your Birth Month").grid(row=3, column=1, padx=40, pady=5)
Label(root, text="Your Birth Day").grid(row=4, column=1, padx=40, pady=5)

# Variables
NameVariable = StringVar()
YearVariable = StringVar()
MonthVariable = StringVar()
DayVariable = StringVar()

# Entries
Entry(root, textvariable=NameVariable).grid(row=1, column=2)
Entry(root, textvariable=YearVariable).grid(row=2, column=2)
Entry(root, textvariable=MonthVariable).grid(row=3, column=2)
Entry(root, textvariable=DayVariable).grid(row=4, column=2)

# Button
Button(root, text="Calculate Age", command=apple).grid(row=5, column=1, columnspan=2, pady=10)

# Result Label (empty at start)
result_label = Label(root, text="")
result_label.grid(row=6, column=1, columnspan=2)

root.mainloop()