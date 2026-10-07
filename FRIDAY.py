import os
import tkinter as tk
import threading
from tkinter import *
from tkinter.ttk import *
import sys
root = tk.Tk()
lbl1 = tk.Label(root, padx=10, pady=5, fg='black', font=('helvetica', 12, 'bold'), text="F.R.I.D.A.Y")
lbl1.pack()

img = PhotoImage(file="./logo/btnlogo.png")
photoL = Label(root, image=img).pack(pady=5)

lbl = tk.Label(root, padx=10, pady=5, bg='gray90', fg='blue', font=('helvetica', 10, 'bold'), text="Start Your Virtual Assistant F.R.I.D.A.Y")
lbl.pack()
can = tk.Canvas(root, width=300, height=300, bg='gray90', relief='raised')
can.pack()

def runP():
    T2 = 'cmd /c "python ./JARVIS.py"'
    os.system('cmd /c '+T2)

entry1 = tk.Entry(root)

def Q():
    sys.exit()
    #T4 = 'cmd /c "taskkill / f / im FRIDAY.py"'
    #os.system('cmd /c ' + T4)

def openF():
    T1 = 'cmd /c "python ./tic.py"'
    os.system('cmd /c ' + T1)

root.title("FRIDAY Virtual Assistant")
root.iconbitmap('./logo/logofriday.ico')
#Pa = photo.pack()
def TIC():
    tic = threading.Thread(target=openF)
    tic.start()

def FRIDAY():
    friday = threading.Thread(target=runP)
    friday.start()

button3 = tk.Button(text=' Close ', command=Q, bg='red', fg='white', font=('helvetica', 12, 'bold'))
button4 = tk.Button(text=' T.I.C ', command=TIC, bg='red', fg='white', font=('helvetica', 12, 'bold'))
button2 = tk.Button(text=' Start F.R.I.D.A.Y ', command=FRIDAY, bg='blue', fg='white', font=('helvetica', 12, 'bold'))

can.create_window(150, 100, window=button2)
can.create_window(100, 250, window=button3)
can.create_window(200, 250, window=button4)

root.mainloop()
