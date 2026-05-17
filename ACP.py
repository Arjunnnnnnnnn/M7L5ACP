from tkinter import *

a = Tk()
a.title("Length Converter App")
a.geometry("400x400")
a.config(bg="lavender")

Label(a, text="Password Strength Checker", font=("Arial", 14, "bold"),
      bg="lavender", fg="darkblue").pack(pady=20)

Label(a, text="Enter Password:", font=("Arial", 11),
      bg="lavender", fg="black").pack()

password_var = StringVar()
Entry(a, textvariable=password_var, width=30, font=("Arial", 11),
      show="*").pack(pady=8)

strength_label = Label(a, text="", font=("Arial", 13, "bold"), bg="lavender")
strength_label.pack(pady=15)

info_label = Label(a, text="", font=("Arial", 10), bg="lavender")
info_label.pack()

def check_strength():
    pwd = password_var.get()
    length = len(pwd)

    if length == 0:
        strength_label.config(text="Please enter a password", fg="grey")
        info_label.config(text="")
    elif length <= 5:
        strength_label.config(text="Weak", fg="red")
        info_label.config(text=f"Length: {length} characters", fg="red")
    elif length <= 8:
        strength_label.config(text="Medium", fg="blue")
        info_label.config(text=f"Length: {length} characters", fg="blue")
    elif length <= 12:
        strength_label.config(text="Strong", fg="green")
        info_label.config(text=f"Length: {length} characters", fg="green")
    else:
        strength_label.config(text="Very Strong", fg="darkgreen")
        info_label.config(text=f"Length: {length} characters", fg="darkgreen")

Button(a, text="Check Strength", command=check_strength,
       font=("Arial", 11, "bold"), bg="darkblue", fg="white",
       width=18, relief=FLAT).pack(pady=10)



a.mainloop()