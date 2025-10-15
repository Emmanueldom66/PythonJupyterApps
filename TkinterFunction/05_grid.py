import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

window = tk.Tk()
window.geometry('900x600')
window.resizable(0,0)
window.configure(background = '#1d2d44')
window.title('My window')

#Grid  Configuration (columns)
window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.columnconfigure(2, weight=1)


#Grid  Configuration (rows)
window.rowconfigure(0, weight=1)
window.rowconfigure(1, weight=1)
window.rowconfigure(2, weight=1)

#Create buttons
bttn1 = ttk.Button(window, text='Button1')
bttn2 = ttk.Button(window, text='Button2')
bttn3 = ttk.Button(window, text='Button3')

#Buttons arrray in Horizontal mode
# bttn1.grid(row=0, column=0)
# bttn2.grid(row=0, column=1)
# bttn3.grid(row=0, column=2)

#Buttons arrray in Vertical mode
# bttn1.grid(row=0, column=0)
# bttn2.grid(row=1, column=0)
# bttn3.grid(row=2, column=0)

#Buttons arrray in Diagonal mode
bttn1.grid(row=0, column=0, sticky=tk.N)
bttn2.grid(row=1, column=1, sticky=tk.NE)
bttn3.grid(row=2, column=2, sticky=tk.SE)

#Visibility of the window 
window.mainloop()