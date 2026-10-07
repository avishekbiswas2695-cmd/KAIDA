import os
import tkinter as tk
import threading

root = tk.Tk()

lbl1 = tk.Label(root, padx=10, pady=5, fg='black', font=('helvetica', 12, 'bold'), text="Test Your Internet Connection")
lbl1.pack()

can = tk.Canvas(root, width=300, height=300, bg='gray90', relief='raised')
can.pack()

entry1 = tk.Entry(root)
def my():
    x1 = entry1.get()
    os.system('cmd /c '+x1)

root.title("Internet Connection")
root.iconbitmap('./logo/logofriday.ico')

button1 = tk.Button(text=' Run Command ', command=my, bg='green', fg='white', font=('helvetica', 12, 'bold'))
button3 = tk.Button(text=' Close ', command=quit, bg='red', fg='white', font=('helvetica', 12, 'bold'))

can.create_window(150, 80, window=entry1)
can.create_window(150, 120, window=button1)
can.create_window(150, 200, window=button3)


#creating a function
def enter_function(event):
    button1.invoke()

#going to bind main window with enter key...
root.bind('<Return>', enter_function)

root.mainloop()
