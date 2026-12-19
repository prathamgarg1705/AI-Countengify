# Importing Libraries
import tkinter as tk
from tkinter import ttk
from tkinter import *
from PIL import Image,  ImageTk
import numpy as np
import cv2 

 
#Formatting the first screen
tnk=tk.Tk()
tnk.title('AI Countengify: Count Passengers and Notify')
tnk.geometry('1000x600')
tnk.resizable (False, False)
icon=PhotoImage(file="logo.png")
tnk.iconphoto(True,icon)
bg=PhotoImage(file="bg.png")
label=Label(tnk, image=bg)
label.pack()
entry_1 = Entry(tnk,font=("comic sans ms", 24), fg='white', bg="blue", justify='center')
entry_1.place(x=300,y=325)
b=PhotoImage(file="submit.png")

def save_text():
   s=entry_1.get()
   text_file = open("file.txt", "w")
   text_file.write(s)
   text_file.close()
def start():
    save_text()
    tnk.destroy()
    import monitor
Button(tnk, image=b,command=lambda: [start()]).place(x=430,y=400)
tnk.mainloop()
