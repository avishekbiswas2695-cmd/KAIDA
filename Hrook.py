import tkinter as tk
from tkinter import *
from tkinter import scrolledtext
from tkinter import messagebox
from tkinter import simpledialog
import subprocess
import sys
import threading
import os

convo = [
    'nslookup "Ex-google.com"',
    'tracert "Ex-google.com"',
    'arp -a',
    'route print',
    'ipconfig /all',
    'nestat -an',
    'show Wi-Fi Password:\n cd/ \n netsh\nwlan show profile\nwlan show profile "SSID" key=clear',
    'start notepad "Ex-hope.txt"',
    'start "Ex-hope.doc"',
    'net user "pc_name"',
    'tasklist',
    'sigverif',
    'driverquery',
    'driverquery -v',
    'driverquery -si',
    'pathping "ip address"',
    'powercfg/Q',
    'powercfg/LIST',
    'systeminfo',
    'cacls',
    'doskey/history',
    'getmac',
    'wmic bios get serialnumber',
    'ping -t -l 65500 "ip address" "- it is a flood attack command"',
    'dxdiag',
    'netsh wlan show profile',
    'shutdown',
    'about'
]
root = tk.Tk()
#root.attributes('-fullscreen', True)
root.title("Hack Tool")
root.iconbitmap('./logo/logofriday.ico')
root.geometry('500x650')
lbl = tk.Label(root, text="Hello Sir..!!")
lbl.pack()
can = tk.Canvas(root, width=500, height=100, bg='gray90', relief='raised')
can.pack()


frame = Frame(root)
sc = Scrollbar(frame)
msgs = Listbox(frame, width=80, height=20, yscrollcommand=sc.set)
sc.pack(side=RIGHT, fill=Y)
msgs.pack(side=LEFT, fill=BOTH, pady=10)
sc.config(command=msgs.yview)
frame.pack()
class AutocompleteEntry(Entry):
    def __init__(self, convo, *args, **kwargs):

        Entry.__init__(self, *args, **kwargs)
        self.convo = convo
        self.var = self["textvariable"]
        if self.var == '':
            self.var = self["textvariable"] = StringVar()

        self.var.trace('w', self.changed)
        self.bind("<Right>", self.selection)
        self.bind("<Up>", self.up)
        self.bind("<Down>", self.down)

        self.lb_up = False

    def changed(self, name, index, mode):

        if self.var.get() == '':
            self.lb.destroy()
            self.lb_up = False
        else:
            words = self.comparison()
            if words:
                if not self.lb_up:
                    self.lb = Listbox(width=80, height=20)
                    self.lb.bind("<Double-Button-1>", self.selection)
                    self.lb.bind("<Right>", self.selection)
                    self.lb.place(x=self.winfo_x(), y=self.winfo_y() + self.winfo_height())
                    self.lb_up = True

                self.lb.delete(0, END)
                for w in words:
                    self.lb.insert(END, w)
            else:
                if self.lb_up:
                    self.lb.destroy()
                    self.lb_up = False

    def selection(self, event):

        if self.lb_up:
            self.var.set(self.lb.get(ACTIVE))
            self.lb.destroy()
            self.lb_up = False
            self.icursor(END)

    def up(self, event):

        if self.lb_up:
            if self.lb.curselection() == ():
                index = '0'
            else:
                index = self.lb.curselection()[0]
            if index != '0':
                self.lb.selection_clear(first=index)
                index = str(int(index) - 1)
                self.lb.selection_set(first=index)
                self.lb.activate(index)

    def down(self, event):

        if self.lb_up:
            if self.lb.curselection() == ():
                index = '0'
            else:
                index = self.lb.curselection()[0]
            if index != END:
                self.lb.selection_clear(first=index)
                index = str(int(index) + 1)
                self.lb.selection_set(first=index)
                self.lb.activate(index)

    def comparison(self):
        pattern = re.compile('.*' + self.var.get() + '.*')
        return [w for w in self.convo if re.match(pattern, w)]

lb2 = tk.Label(root, text="Enter Your Command", pady=10)
lb2.pack()

canv = tk.Canvas(root, width=500, height=40, bg='gray90', relief='raised')
canv.pack()

#textF = tk.Entry(root, bg='#E4C5FF', width=36, font=(20))
#textF.pack(fill=X, pady=10)
textF = AutocompleteEntry(convo, root, bg='#E4C5FF', width=36, font=(20))
textF.pack(fill=X, pady=10)


def cmd():
    inputes = textF.get()
    textF.delete(0, END)
    # messagebox.showinfo('Message title', 'Message content')
    answer = str(inputes)
    cmd = answer + ' > store/command.txt'
    if answer is not None:
        lbl.configure(text=answer)
        msgs.insert(END, answer)
        print("Your command ", answer)
    else:
        print("You don't have a command")

    p = subprocess.Popen(cmd, shell=True, stderr=subprocess.PIPE)
    while True:
        out = p.stderr.read(1)
        if out == '' and p.poll() != None:
            break
        if out != '':
            try:
                sys.stdout.writable(out)
                sys.stdout.flush()
            except Exception as e:
                break
                print(e)
    f = open("store/command.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

def cmdCho():
    TEXTS = str(textF.get())
    textF.delete(0, END)
    pcmd = TEXTS + ' > store/Excommand.txt'
    if TEXTS is not None:
        lbl.configure(text=TEXTS)
        msgs.insert(END, TEXTS)
        print("Your command ", TEXTS)
    else:
        print("You don't have a command")

    os.system('cmd /k ' + pcmd + ' > store/command.txt')
    f = open("store/command.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

def ping():
    #messagebox.showinfo('Message title', 'Message content')
    answer = simpledialog.askstring("Input", "Command", parent=root)
    cmd = 'ping '+str(answer)+' > store/ping.txt'
    if answer is not None:
        lbl.configure(text='ping '+answer)
        msgs.insert(END, 'ping '+answer)
        print("Your command ", answer)
    else:
        print("You don't have a command")

    p = subprocess.Popen(cmd, shell=True, stderr=subprocess.PIPE)
    while True:
        out = p.stderr.read(1)
        if out == '' and p.poll() != None:
            break
        if out != '':
            try:
                sys.stdout.writable(out)
                sys.stdout.flush()
            except Exception as e:
                break
                print(e)
    f = open("store/ping.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

def tracert():
    #messagebox.showinfo('Message title', 'Message content')
    answer = simpledialog.askstring("Input", "Command", parent=root)
    cmd = 'tracert '+str(answer)+' > store/tracert.txt'
    if answer is not None:
        lbl.configure(text='tracert '+answer)
        msgs.insert(END, 'tracert '+answer)
        print("Your command ", answer)
    else:
        print("You don't have a command")

    p = subprocess.Popen(cmd, shell=True, stderr=subprocess.PIPE)
    while True:
        out = p.stderr.read(1)
        if out == '' and p.poll() != None:
            break
        if out != '':
            try:
                sys.stdout.writable(out)
                sys.stdout.flush()
            except Exception as e:
                break
                print(e)
    f = open("store/tracert.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

def arp():
    # messagebox.showinfo('Message title', 'Message content')
    answer = 'arp -a'
    cmd = answer + ' > store/arp.txt'
    if answer is not None:
        lbl.configure(text=answer)
        msgs.insert(END, answer)
        print("Your command ", answer)
    else:
        print("You don't have a command")

    p = subprocess.Popen(cmd, shell=True, stderr=subprocess.PIPE)
    while True:
        out = p.stderr.read(1)
        if out == '' and p.poll() != None:
            break
        if out != '':
            try:
                sys.stdout.writable(out)
                sys.stdout.flush()
            except Exception as e:
                break
                print(e)
    f = open("store/arp.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

def rprint():
    # messagebox.showinfo('Message title', 'Message content')
    answer = 'route print'
    cmd = answer + ' > store/rprint.txt'
    if answer is not None:
        lbl.configure(text=answer)
        msgs.insert(END, answer)
        print("Your command ", answer)
    else:
        print("You don't have a command")

    p = subprocess.Popen(cmd, shell=True, stderr=subprocess.PIPE)
    while True:
        out = p.stderr.read(1)
        if out == '' and p.poll() != None:
            break
        if out != '':
            try:
                sys.stdout.writable(out)
                sys.stdout.flush()
            except Exception as e:
                break
                print(e)
    f = open("store/rprint.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

def ipconfig():
    # messagebox.showinfo('Message title', 'Message content')
    answer = 'ipconfig /all'
    cmd = answer + ' > store/ipconfig-all.txt'
    if answer is not None:
        lbl.configure(text=answer)
        msgs.insert(END, answer)
        print("Your command ", answer)
    else:
        print("You don't have a command")

    p = subprocess.Popen(cmd, shell=True, stderr=subprocess.PIPE)
    while True:
        out = p.stderr.read(1)
        if out == '' and p.poll() != None:
            break
        if out != '':
            try:
                sys.stdout.writable(out)
                sys.stdout.flush()
            except Exception as e:
                break
                print(e)
    f = open("store/ipconfig-all.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

def netstat():
    # messagebox.showinfo('Message title', 'Message content')
    answer = 'netstat -an'
    cmd = answer + ' > store/netstat.txt'
    if answer is not None:
        lbl.configure(text=answer)
        msgs.insert(END, answer)
        print("Your command ", answer)
    else:
        print("You don't have a command")

    p = subprocess.Popen(cmd, shell=True, stderr=subprocess.PIPE)
    while True:
        out = p.stderr.read(1)
        if out == '' and p.poll() != None:
            break
        if out != '':
            try:
                sys.stdout.writable(out)
                sys.stdout.flush()
            except Exception as e:
                break
                print(e)
    f = open("store/netstat.txt", "r")
    line = f.readline()
    while line:
        print(line)
        msgs.insert(END, line)
        line = f.readline()
    f.close()
    msgs.insert(END, "----------------------------------------------------------------")

#threading
def cmdChoT():
    T1 = threading.Thread(target=cmdCho)
    T1.start()

def cmdT():
    T2 = threading.Thread(target=cmd)
    T2.start()

def comp():
    query = textF.get()
    if 'help' in query:
        textF.delete(0, END)
        f = open("store/help.txt", "r")
        line = f.readline()
        while line:
            print(line)
            msgs.insert(END, line)
            line = f.readline()
        f.close()
        msgs.insert(END, "----------------------------------------------------------------")
    elif 'about' in query:
        textF.delete(0, END)
        f = open("store/about.txt", "r+")
        line = f.readline()
        while line:
            print(line)
            msgs.insert(END, line)
            line = f.readline()
        f.close()
        msgs.insert(END, "----------------------------------------------------------------")

    else:
        cmdT()

ping = tk.Button(text=' ping ', command=ping, bg='blue', fg='white', font=('helvetica', 12, 'bold'))
tracert = tk.Button(text=' tracert ', command=tracert, bg='blue', fg='white', font=('helvetica', 12, 'bold'))
arp = tk.Button(text=' arp ', command=arp, bg='blue', fg='white', font=('helvetica', 12, 'bold'))
rprint = tk.Button(text='route print', command=rprint, bg='blue', fg='white', font=('helvetica', 12, 'bold'))
ipconfig = tk.Button(text='ipconfig', command=ipconfig, bg='blue', fg='white', font=('helvetica', 12, 'bold'))
netstat = tk.Button(text='netstat', command=netstat, bg='blue', fg='white', font=('helvetica', 12, 'bold'))
cmmd = tk.Button(text=' cmd ', command=cmdChoT, bg='blue', fg='white', font=('helvetica', 12, 'bold'))

can.create_window(31, 22, window=cmmd)
can.create_window(90, 22, window=ping)
can.create_window(158, 22, window=tracert)
can.create_window(222, 22, window=arp)
can.create_window(297, 22, window=rprint)
can.create_window(385, 22, window=ipconfig)
can.create_window(460, 22, window=netstat)

run = tk.Button(text=' Run ', command=comp, bg='#FA2E2E', fg='white', font=('helvetica', 12, 'bold'))
canv.create_window(223, 22, window=textF)
canv.create_window(470, 22, window=run)

#creating a function
def enter_function(event):
    run.invoke()

#going to bind main window with enter key...
root.bind('<Return>', enter_function)

root.mainloop()