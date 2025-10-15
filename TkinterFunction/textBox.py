import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

window = tk.Tk()
window.geometry('900x600')
window.resizable(0,0)
window.configure(background = '#1d2d44')
window.title('My window')

def show():
    text = text_box.get()
    print(f'Text typed: {text}')
    label['text'] = text

#Text Box
text_box = ttk.Entry(window, font=('Arial', 15))
text_box.pack(pady=40)

#Create a button
bttn = ttk.Button(window, text='Send', command=show)
bttn.pack(pady=30)

#Create a label
label = ttk.Label(window, text='Initial Value')
label.pack(pady=20)

#Visibility of the window 
window.mainloop()