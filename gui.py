import tkinter as tk
root = tk.Tk()
root.title("Base GUI")
root.geometry("600x400")
my_color = "#0c0e14"
root.configure(bg=my_color)

logo_img = tk.PhotoImage(file="logo.png")
logo_label = tk.Label(root, image=logo_img, bg=my_color, bd=0)
logo_label.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()