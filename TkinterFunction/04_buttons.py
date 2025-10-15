import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

window = tk.Tk()
window.geometry('900x600')
window.resizable(0,0)
window.configure(background = '#1d2d44')
window.title('My window')

def greet(response):
    print(f'Hello There, {response}')
    showinfo(title='Response', message=response)

#buttons
btn1 = ttk.Button(window, text='Hello there...', command= lambda: greet('General Kenobi'))
btn1.pack(pady=20)


#Visibility of the window 
window.mainloop()