import tkinter

#Create window
window = tkinter.Tk()

#Resize window
window.geometry('900x600')

#Block window size
window.resizable(0,0)

#Change background Color
window.configure(background = '#1d2d44')

#Change window title
window.title('My window')

#Visibility of the window 
window.mainloop()