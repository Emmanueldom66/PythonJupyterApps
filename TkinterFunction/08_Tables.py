import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

window = tk.Tk()
window.geometry('900x600')
window.resizable(0,0)
window.configure(background = '#1d2d44')
window.title('Tables Management')

#Configuring Grid
window.columnconfigure(0, weight=1)
window.rowconfigure(1, weight=0)

#Set up a Style
style = ttk.Style()
style.theme_use('clam') # Dark Theme
style.configure('Treeview', background = 'black', foreground = 'white',
                fieldbackground = 'black', rowheight = 30)
style.map('Treeview', background = [('selected', 'darkblue')])

#Defining Columns
columns = ('Id', 'Name', 'Age')
table = ttk.Treeview(window, columns=columns, show = 'headings')

table.heading('Id', text='Id', anchor=tk.CENTER)
table.heading('Name', text='Name', anchor=tk.W)
table.heading('Age', text='Age', anchor=tk.W)

#Column Format
table.column('Id', width=80, anchor=tk.CENTER)
table.column('Name', width=120, anchor=tk.W)
table.column('Age', width=120, anchor=tk.W)

#loading data to table
data = ((1, 'Emmanuel', 23),(2, 'Thomas', 25))
for person in data:
    table.insert(parent='', index=tk.END, values=person)

table.grid(row=0, column=0, sticky=tk.NSEW)

#Creating a Scroll bar
scrollbar = ttk.Scrollbar(window, orient=tk.VERTICAL, command=table.yview)
table.configure(yscroll=scrollbar.set)
scrollbar.grid(row=0, column=1, sticky=tk.NS)

#Show selected data on screen
def show_selected(event):
    #print('Executing selected method....')
    element_selected = table.selection() # item
    element = table.item(element_selected)
    person = element['values']
    print(person)
    showinfo(title='Selected Data', message=f'Person: {person}')

# Associating event select from table
table.bind('<<TreeviewSelect>>', show_selected)
#Visibility of the window 
window.mainloop()