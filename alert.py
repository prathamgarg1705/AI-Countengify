import tkinter as tk
from tkinter import ttk
from tkinter import *
from PIL import Image,  ImageTk
def display():
    from playsound3 import playsound
    playsound("alert.mp3")

    win = tk.Tk()
    win.title('Vehicle has been OVERLOADED')
    icon=PhotoImage(file="logo.png")
    win.iconphoto(True,icon)
    win.geometry('1000x600')
    bg=PhotoImage(file='bg2.png')
    label=Label(win, image=bg)
    label.pack()
    image1 = Image.open("overloaded.jpg")
    image = image1.resize((640, 440))
    image2 =  ImageTk.PhotoImage(image)
    image_label = ttk.Label(win , image =image2)
    image_label.place(x = 200 , y = 150)
    win.mainloop()
