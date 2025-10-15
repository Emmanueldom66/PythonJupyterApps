import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo


class WindowApp(tk.Tk):
    def __init__(self, screenName = None, baseName = None, className = "Tk", useTk = True, sync = False, use = None):
        super().__init__(screenName, baseName, className, useTk, sync, use)
        self.configureWindowSettings()
        self.configureWindowGrid()
        self.showTable()
        
        
    def configureWindowSettings(self):
        self.geometry('900x600')
        self.resizable(0,0)
        self.configure(background = '#1d2d44')
        self.title('Tables Management with POO')
        
    def configureWindowGrid(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=0)
        
    def showTable(self):
        style = ttk.Style()
        style.theme_use('clam') # Dark Theme
        style.configure('Treeview', background = 'black', foreground = 'white',
                        fieldbackground = 'black', rowheight = 30)
        style.map('Treeview', background = [('selected', 'darkblue')])
        
        #Defining Columns
        columns = ('Id', 'Name', 'Age')
        self.table = ttk.Treeview(self, columns=columns, show = 'headings')
        
        self.table.heading('Id', text='Id', anchor=tk.CENTER)
        self.table.heading('Name', text='Name', anchor=tk.W)
        self.table.heading('Age', text='Age', anchor=tk.W)
        
        #Column Format
        self.table.column('Id', width=80, anchor=tk.CENTER)
        self.table.column('Name', width=120, anchor=tk.W)
        self.table.column('Age', width=120, anchor=tk.W)
        
        #loading data to table
        data = ((1, 'Emmanuel', 23),(2, 'Thomas', 25))
        for person in data:
            self.table.insert(parent='', index=tk.END, values=person)
        
        self.table.grid(row=0, column=0, sticky=tk.NSEW)
        
        self.table.bind('<<TreeviewSelect>>', self.show_selected)
        
        #Creating a Scroll bar
        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.table.yview)
        self.table.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky=tk.NS)
        
        
    def show_selected(self, event):
        #print('Executing selected method....')
        element_selected = self.table.selection() # item
        element = self.table.item(element_selected)
        person = element['values']
        print(person)
        showinfo(title='Selected Data', message=f'Person: {person}')    
        
if __name__ == '__main__':
    window = WindowApp()
    window.mainloop()