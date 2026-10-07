import wikipedia
from tkinter import *
def answer():
    question = e1.get()
    try:
        answer = wikipedia.summary(question, sentences=2)
        print(answer)
    except wikipedia.exceptions.DisambiguationError as e:
        topics = e.options
        for i, topics in enumerate(topics):
            print(topics)
        e1.delete(0, END)
    e1.delete(0, END)


root = Tk()
root.geometry("400x25")
root.title("WIKI Tool")
root.iconbitmap('./logo/logofriday.ico')
question = StringVar()
e1 = Entry(root, width=50, bg="#FFFFCC", fg="#0000A0", textvariable=question)
e1.grid(row=1, column=1)
b1 = Button(root, text="Search", bg="#6960EC", fg="white", width=12, command=answer)
b1.grid(row=1, column=2)
root.mainloop()