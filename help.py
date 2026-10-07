from tkinter import *

from tkinter import ttk

from tkinter import scrolledtext

window = Tk()

window.title("Query Help Desk")
window.iconbitmap('./logo/logofriday.ico')
window.geometry('500x450')

#txt = scrolledtext.ScrolledText(window, width=40, height=10)

#txt.grid(column=0, row=0)

tab_control = ttk.Notebook(window)

tab1 = ttk.Frame(tab_control)

tab2 = ttk.Frame(tab_control)

tab_control.add(tab1, text='Casual Chat')

tab_control.add(tab2, text='Command')

#//////////////////////////////////////////////////
lbl1 = Label(tab1, text='hello')

lbl1.grid(column=0, row=0)

lbl1 = Label(tab1, text='what is your name ?')

lbl1.grid(column=0, row=1)

lbl1 = Label(tab1, text='who is your creator?')

lbl1.grid(column=0, row=2)

lbl1 = Label(tab1, text='how are you ?')

lbl1.grid(column=0, row=3)

lbl1 = Label(tab1, text='Thank You..!')

lbl1.grid(column=0, row=4)

lbl1 = Label(tab1, text='In which city you live ?')

lbl1.grid(column=0, row=5)

lbl1 = Label(tab1, text='In which language do you talk ?')

lbl1.grid(column=0, row=6)

lbl1 = Label(tab1, text='What is your gender?')

lbl1.grid(column=0, row=7)

lbl1 = Label(tab1, text='Do You like to chat with me?')

lbl1.grid(column=0, row=8)

lbl1 = Label(tab1, text='What is your Version?')

lbl1.grid(column=0, row=9)

lbl1 = Label(tab1, text='Can I Get Your Phone Number?')

lbl1.grid(column=0, row=10)

lbl1 = Label(tab1, text='What are you doing now?')

lbl1.grid(column=0, row=11)

lbl1 = Label(tab1, text='How much do you like me?')

lbl1.grid(column=0, row=12)

lbl1 = Label(tab1, text='What do you think about AI?')

lbl1.grid(column=0, row=13)

lbl1 = Label(tab1, text='Are You a Robot?')

lbl1.grid(column=0, row=14)

lbl1 = Label(tab1, text='Are you a human?')

lbl1.grid(column=0, row=15)

lbl1 = Label(tab1, text='Am I a good person?')

lbl1.grid(column=0, row=16)

lbl1 = Label(tab1, text='Tell me a secret.')

lbl1.grid(column=0, row=17)

lbl1 = Label(tab1, text='do You know Google?')

lbl1.grid(column=0, row=18)

#\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
lbl2 = Label(tab2, text='open YouTube')

lbl2.grid(column=0, row=0)

lbl2 = Label(tab2, text='Bye')

lbl2.grid(column=0, row=1)

lbl2 = Label(tab2, text='open inzento')

lbl2.grid(column=0, row=2)

lbl2 = Label(tab2, text='open google')

lbl2.grid(column=0, row=3)

lbl2 = Label(tab2, text='play music')

lbl2.grid(column=0, row=4)

lbl2 = Label(tab2, text='time please')

lbl2.grid(column=0, row=5)

lbl2 = Label(tab2, text="today's date")

lbl2.grid(column=0, row=6)

lbl2 = Label(tab2, text='current temperature')

lbl2.grid(column=0, row=7)

lbl2 = Label(tab2, text="what's the stat")

lbl2.grid(column=0, row=8)

lbl2 = Label(tab2, text='humidity in atmosphere')

lbl2.grid(column=0, row=9)

lbl2 = Label(tab2, text='atmospheric pressure')

lbl2.grid(column=0, row=10)

lbl2 = Label(tab2, text='cloud status')

lbl2.grid(column=0, row=11)

lbl2 = Label(tab2, text='open arduino')

lbl2.grid(column=0, row=12)

lbl2 = Label(tab2, text='open cmd')

lbl2.grid(column=0, row=13)

lbl2 = Label(tab2, text='open my favourite videos on youtube')

lbl2.grid(column=0, row=14)

lbl2 = Label(tab2, text='open cmd')

lbl2.grid(column=2, row=0)

lbl2 = Label(tab2, text='search from google "with your query"')

lbl2.grid(column=2, row=1)

lbl2 = Label(tab2, text='search from YouTube "with your query"')

lbl2.grid(column=2, row=2)

lbl2 = Label(tab2, text='open facebook')

lbl2.grid(column=2, row=3)

lbl2 = Label(tab2, text='current location')

lbl2.grid(column=2, row=4)

lbl2 = Label(tab2, text='good night')

lbl2.grid(column=2, row=5)

lbl2 = Label(tab2, text='cmd# "Dos Command"')

lbl2.grid(column=2, row=6)

lbl2 = Label(tab2, text='cmd$ "Dos Command"')

lbl2.grid(column=2, row=7)

lbl2 = Label(tab2, text='calculator')

lbl2.grid(column=2, row=8)

lbl2 = Label(tab2, text="what's up")

lbl2.grid(column=2, row=9)

lbl2 = Label(tab2, text='joke')

lbl2.grid(column=2, row=10)

lbl2 = Label(tab2, text='news feed')

lbl2.grid(column=2, row=11)

lbl2 = Label(tab2, text='BBC news')

lbl2.grid(column=2, row=12)

lbl2 = Label(tab2, text='joke')

lbl2.grid(column=2, row=13)

lbl2 = Label(tab2, text='fridaytor')

lbl2.grid(column=2, row=14)

lbl2 = Label(tab2, text='help')

lbl2.grid(column=2, row=15)

lbl2 = Label(tab2, text='wikipedia'+' ')

lbl2.grid(column=0, row=15)

lbl2 = Label(tab2, text='hack')

lbl2.grid(column=0, row=16)

tab_control.pack(expand=1, fill='both')

window.mainloop()