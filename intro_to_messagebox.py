import tkinter as tk
from tkinter import messagebox

def display_info():
    messagebox.showerror(title="Notice",detail="Button is faulty use another time")
    
    


window = tk.Tk()
window.title("Messagebox")

info_button = tk.Button(window,text="Info",command=display_info)
info_button.place(x=20,y=50)


window.mainloop()