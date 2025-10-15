import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo, showerror

window = tk.Tk()
window.geometry('600x400')
window.title('Login')
window.configure(background='#1d2d44')

#Styles
style = ttk.Style()
style.theme_use('clam')
style.configure(window, background = '#1d2d44',
                foreground = 'white', fieldbackground = 'black')

style.configure('TFrame', background = 'black')

window.columnconfigure(0, weight=1)
window.rowconfigure(0, weight=1)

#Setting up new frame
frame = ttk.Frame(window)
frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=3)

label = ttk.Label(frame, text='Login', font=('Times New Roman', '20'))
label.grid(row=0, column=0, columnspan=2)

frame.grid(row=0, column=0)

label_user = ttk.Label(frame, text='User:')
label_user.grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)

user_textbox = ttk.Entry(frame)
user_textbox.grid(row=1, column=1, sticky=tk.E, padx=5, pady=5)

password_label = ttk.Label(frame, text='password')
password_label.grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)

password_textbox = ttk.Entry(frame, show='*')
password_textbox.grid(row=2, column=1, sticky=tk.E, padx=5, pady=5)

login_button = ttk.Button(frame, text='Send')
login_button.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

frame.grid(row=0, column=0)

def Validation(event):
    user = user_textbox.get()
    password = password_textbox.get()
    #user = emmanueldom007, password = 007117pro
    if user == 'emmanueldom007' and password == '007117pro':
        showinfo(title = 'Login', message = 'User Verified!')
        
    else:
        showerror(title = 'Login', message = 'Incorrect user name or password!')

#Associating events to login_button
login_button.bind('<Return>', Validation) #Press on Enter
login_button.bind('<Button-1>', Validation) # Press on mouse, left click

window.mainloop()