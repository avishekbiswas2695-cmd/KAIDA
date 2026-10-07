import tkinter as tk
from tkinter import *
from tkinter import ttk
import pickle
import os
import sys
from datetime import datetime
import threading
from tkinter.ttk import *
import tkinter.font as font
from NewLogin import callMain as C
from tkinter import messagebox
creds = './store/tempfile.dat'  # This just sets the variable creds to 'tempfile.temp'

def About():
    messagebox.showinfo("About F.R.I.D.A.Y Memorizer",
                        "Author: Avishek Biswas\nSoftware: Memorizer (F.R.I.D.A.Y Memorizer)\nVersion: 1.1\nThis program is distributed in the hope that it will be useful,\n but WITHOUT ANY WARRANTY; ")

def Signup():  # This is the signup definition,
    creds = './store/tempfile.dat'  # This just sets the variable creds to 'tempfile.temp'

    global pwordE  # These globals just make the variables global to the entire script, meaning any definition can use them
    global nameE
    global roots

    roots = Tk()  # This creates the window, just a blank one.
    roots.title('Signup')  # This renames the title of said window to 'signup'
    roots.geometry("230x120")
    roots.iconbitmap('./logo/logofriday.ico')
    intruction = Label(roots, text='Please Enter new Credidentials\n')
    # This puts a label, so just a piece of text saying 'please enter blah'
    intruction.grid(columnspan=2, sticky=N)
    # This just puts it in the window, on row 0, col 0. If you want to learn more look up a tkinter tutorial :)

    nameL = Label(roots, text='New Username: ')  # This just does the same as above, instead with the text new username.
    pwordL = Label(roots, text='New Password: ')  # ^^
    nameL.grid(row=1, column=0, sticky=W)
    # Same thing as the instruction var just on different rows. :) Tkinter is like that.
    pwordL.grid(row=2, column=0, sticky=W)  # ^^

    nameE = Entry(roots)  # This now puts a text box waiting for input.
    pwordE = Entry(roots, show='*')
    # Same as above, yet 'show="*"' What this does is replace the text with *, like a password box :D
    nameE.grid(row=1, column=1)  # You know what this does now :D
    pwordE.grid(row=2, column=1)  # ^^

    signupButton = Button(roots, width=10, text='Signup', command=FSSignup)
    # This creates the button with the text 'signup', when you click it, the command 'fssignup' will run. which is the def
    signupButton.grid(pady=10, columnspan=4, sticky=SE)
    roots.mainloop()  # This just makes the window keep open, we will destroy it soon

def FSSignup():
    creds = './store/tempfile.dat'  # This just sets the variable creds to 'tempfile.temp'

    alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*].[()_-{}:"<>?/|+-*~`,'
    key = 5
    encrypt = ''
    encryptt = ''

    with open(creds, 'w') as f:  # Creates a document using the variable we made at the top.
        f.write(nameE.get())  # nameE is the variable we were storing the input to. Tkinter makes us use .get() to get the actual string.
        f.write('\n')  # Splits the line so both variables are on different lines.

        Sr = str(pwordE.get())
        for i in Sr:
            position = alphabet.find(i)
            P = alphabet[position]
            newposition = (position + (key)) % 92
            encrypt += alphabet[newposition]

        for i in encrypt:
            positionn = alphabet.find(i)
            PP = alphabet[positionn]
            newpositionn = (positionn + (key)) % 92
            encryptt += alphabet[newpositionn]

        print(encryptt)

        f.write(encryptt)  # Same as nameE just with pword var
        f.close()  # Closes the file

    roots.destroy()  # This will destroy the signup window. :)

def DelUser():
    creds = './store/tempfile.dat'  # This just sets the variable creds to 'tempfile.temp'

    os.remove(creds)  # Removes the file
    #rootA.destroy()  # Destroys the login window
    Signup()  # And goes back to the start!

def MAINVIEW():
    creds = './store/tempfile.dat'  # This just sets the variable creds to 'tempfile.temp'

    #from addContact as T
    root = tk.Tk()
    #root.geometry("Resizable")
    root.geometry("595x475")
    root.configure(bg='#FFFFFF')
    root.title("F.R.I.D.A.Y. - Memorizer")
    root.iconbitmap('./logo/logofriday.ico')

    my_menu = Menu(root)
    root.config(menu=my_menu)

    # creating menu
    Main_menu = Menu(my_menu)
    my_menu.add_cascade(label="Content", menu=Main_menu)
    Main_menu.add_command(label="New User", command=Signup)
    Main_menu.add_command(label="Delete All User", command=DelUser)
    Main_menu.add_separator()
    Main_menu.add_command(label="Exit", command=quit)

    # creating menu
    Main_menu1 = Menu(my_menu)
    my_menu.add_cascade(label="About", menu=Main_menu1)
    Main_menu1.add_command(label="About Memorizer", command=About)

    Side_canv = tk.Canvas(root, width=130, height=465, borderwidth=2, highlightthickness=2, bg='gray90', relief='raised')
    Side_canv.pack(side=LEFT, pady=5)

    style0 = ttk.Style()
    style0.configure("BW0.TLabel", foreground="black", background="#FEFCFF", width=450, height=465, borderwidth=2, highlightthickness=2)

    style = ttk.Style()
    style.configure("BW.TLabel", foreground="black", background="#F87217", width=450, height=465, borderwidth=2, highlightthickness=2)

    style1 = ttk.Style()
    style1.configure("BW1.TLabel", foreground="black", background="#3BB9FF", width=450, height=465, borderwidth=2, highlightthickness=2)

    style2 = ttk.Style()
    style2.configure("BW2.TLabel", foreground="black", background="#FF2400", width=450, height=465, borderwidth=2, highlightthickness=2)

    style3 = ttk.Style()
    style3.configure("BW3.TLabel", foreground="black", background="#7F38EC", width=450, height=465, borderwidth=2, highlightthickness=2)


    tab_control = ttk.Notebook(root)


    tab0 = ttk.Frame(tab_control, style="BW0.TLabel")

    tab1 = ttk.Frame(tab_control, style="BW.TLabel")

    tab2 = ttk.Frame(tab_control, style="BW1.TLabel")

    tab3 = ttk.Frame(tab_control, style="BW2.TLabel")

    tab4 = ttk.Frame(tab_control, style="BW3.TLabel")

    tab_control.add(tab0, text=' Home ')

    frame0 = Frame(tab0)
    Label0 = Label(frame0, text="Welcome to F.R.I.D.A.Y - Memorizer")
    Label0.pack(side=TOP, fill=BOTH, padx=120, pady=5)
    sc0 = Scrollbar(frame0)
    ss0 = Scrollbar(frame0, orient=HORIZONTAL)
    msgs0 = Listbox(frame0, width=80, height=27, yscrollcommand=sc0.set, xscrollcommand=ss0.set)
    sc0.pack(side=RIGHT, fill=Y)
    ss0.pack(side=BOTTOM, fill=X)
    msgs0.pack(side=LEFT, fill=BOTH, pady=10)
    sc0.config(command=msgs0.yview)
    ss0.config(command=msgs0.xview)
    # ss.config(command=msgs.xview)
    frame0.pack(side=RIGHT, padx=5, pady=5)

    tab_control.add(tab1, text='Add Content')

    tab_control.add(tab2, text='Delete Content')

    tab_control.add(tab3, text='View Content')

    tab_control.add(tab4, text='Search Content')

    tab_control.pack(side=RIGHT, padx=5, pady=5, expand=1, fill='both')

    def home():
        msgs0.insert(END, "About - F.R.I.D.A.Y Memorizer")
        msgs0.insert(END, "Author: Avishek Biswas")
        msgs0.insert(END, "Software: Memorizer (F.R.I.D.A.Y Memorizer)")
        msgs0.insert(END, "Version: 1.1")
        msgs0.insert(END, "This program is distributed in the hope that it will be useful,")
        msgs0.insert(END, "but WITHOUT ANY WARRANTY;")
        msgs0.insert(END, "----------------------------------------------------------------")
        msgs0.insert(END, "-> How to Add New User Content ? ")
        msgs0.insert(END, "-> Click on Add Content -> Then Fill the data on the tab of Add Contact -> Then click Save.")
        msgs0.insert(END, "-> How to View All Content Details of User? ")
        msgs0.insert(END, "-> Click on View Info -> Then click on tab View Contact.")
        msgs0.insert(END, "-> How to Delete User Content ? ")
        msgs0.insert(END, "-> Click on Delete Info -> Then Fill the data on the tab of Delete Content -> Then click Delete.")
        msgs0.insert(END, "-> How to Search User Content ? ")
        msgs0.insert(END, "-> Click on Search Info -> Then Fill the data on the tab of Search Content -> Then click Search.")
        msgs0.insert(END, "-> How to Close Application ? ")
        msgs0.insert(END, "-> Click on Close")
        msgs0.insert(END, "----------------------------------------------------------------")
        msgs0.insert(END, "-> How to Change User Login Id And Password ? ")
        msgs0.insert(END, "-> Click on Content menu -> Then click on  'New User' -> Then Fill the data -> click Signup")
        msgs0.insert(END, "-> How to Delete User login Id and Password ? ")
        msgs0.insert(END, "-> Click on Content menu -> Then click on  'Delete All User'")
        msgs0.insert(END, "-> How to Exit the Application ? ")
        msgs0.insert(END, "-> Click on Content menu -> Then click on  'Exit'")
        msgs0.insert(END, "-> How to View Details about the Software : F.R.I.D.A.Y - Memorizer ? ")
        msgs0.insert(END, "-> Click on About menu -> Then click on  'About Memorizer'")
        msgs0.insert(END, "----------------------------------------------------------------")
    def adding():
        #import addContact as T
        #T.saveContact()

        def saveContact():
            Right_canv = Canvas(tab1, width=450, height=465, borderwidth=2, highlightthickness=2, bg='gray90',
                                relief='raised')
            Right_canv.pack(side=RIGHT, padx=5, pady=5)

            # Titel_canv = tk.Canvas(root, width=396, height=40, bg='gray90', relief='raised')
            # Right_canv.create_window(225, 22, window=Titel_canv)
            Titel = Label(tab1,  font=('helvetica', 12, 'bold'), text="Enter Your Account Details")
            Right_canv.create_window(220, 22, window=Titel)

            # Name of Account User
            name = Label(tab1, font=('helvetica', 12, 'bold'), text="Name of Account User")
            name.pack(fill=X, pady=5)
            Right_canv.create_window(220, 55, window=name)

            name_canv = Canvas(tab1, width=396, height=40, bg='white', relief='raised')
            Right_canv.create_window(220, 88, window=name_canv)

            name_textF = Entry(tab1, width=34, font=(20))
            name_textF.pack(fill=X, pady=10)
            Right_canv.create_window(220, 88, window=name_textF)

            # Application Name
            app = Label(tab1, font=('helvetica', 12, 'bold'), text="Application Name")
            app.pack(fill=X, pady=5)
            Right_canv.create_window(220, 125, window=app)

            app_canv = Canvas(tab1, width=396, height=40, bg='white', relief='raised')
            Right_canv.create_window(220, 160, window=app_canv)

            app_textF = Entry(tab1, width=34, font=(20))
            app_textF.pack(fill=X, pady=40)
            Right_canv.create_window(220, 160, window=app_textF)

            # Account ID
            app_id = Label(tab1, font=('helvetica', 12, 'bold'), text="Account ID")
            app_id.pack(fill=X, pady=5)
            Right_canv.create_window(220, 195, window=app_id)

            id_canv = Canvas(tab1, width=396, height=40, bg='white', relief='raised')
            Right_canv.create_window(220, 230, window=id_canv)

            id_textF = Entry(tab1, width=34, font=(20))
            id_textF.pack(fill=X, pady=5)
            Right_canv.create_window(220, 230, window=id_textF)

            # Account Password
            password = Label(tab1, font=('helvetica', 12, 'bold'), text="Account Password")
            password.pack(fill=X, pady=5)
            Right_canv.create_window(220, 265, window=password)

            password_canv = Canvas(tab1, width=396, height=40, bg='white', relief='raised')
            Right_canv.create_window(220, 300, window=password_canv)

            password_textF = Entry(tab1, textvariable=password, show='*', width=34, font=(20))
            password_textF.pack(fill=X, pady=5)
            Right_canv.create_window(220, 300, window=password_textF)

            def newContact():
                now = datetime.now()
                DT = now.strftime("%d/%m/%Y %H:%M:%S")
                Profile_name = pickle.load(open("./store/contact.dat", "rb"))

                print("Contact Book")
                name = str(name_textF.get())
                app = str(app_textF.get())
                Account_ID = str(id_textF.get())
                Password = str(password_textF.get())

                name_textF.delete(0, END)
                app_textF.delete(0, END)
                id_textF.delete(0, END)
                password_textF.delete(0, END)
                try:
                    if (name not in Profile_name):
                        print("Not in")

                        profile = {name: {app: {DT: [name, app, Account_ID, Password]}}}
                        Profile_name.update(profile)
                        new_Profile_name = Profile_name
                        pickle.dump(new_Profile_name, open("./store/contact.dat", "wb"))

                    else:
                        name = name + " " + str(len(Profile_name))
                        profile = {name: {app: {DT: [name, app, Account_ID, Password]}}}
                        Profile_name.update(profile)
                        new_Profile_name = Profile_name
                        pickle.dump(new_Profile_name, open("./store/contact.dat", "wb"))

                except Exception as e:
                    msgs.insert(END, "Error : " + str(e))
                    print(e)

            button3 = Button(tab1, width=20, text=' Save ', command=newContact)
            button3.pack(pady=10)
            Right_canv.create_window(220, 350, window=button3)

            # creating a function
            def enter_function(event):
                button3.invoke()

            # going to bind main window with enter key...
            root.bind('<Return>', enter_function)

        saveContact()

    def deleting():
        #import delContact as D
        #D.saveContact()

        def saveContact():
            Right_canv = Canvas(tab2, width=450, height=465, borderwidth=2, highlightthickness=2, bg='gray90',
                                   relief='raised')
            Right_canv.pack(side=RIGHT, padx=5, pady=5)


            # Titel_canv = tk.Canvas(root, width=396, height=40, bg='gray90', relief='raised')
            # Right_canv.create_window(225, 22, window=Titel_canv)
            Titel = Label(tab2, font=('helvetica', 12, 'bold'), text="Enter Your Account Details")
            Right_canv.create_window(220, 22, window=Titel)

            # Name of Account User
            name = Label(tab2, font=('helvetica', 12, 'bold'), text="Name of Account User")
            name.pack(fill=X, pady=5)
            Right_canv.create_window(220, 66, window=name)

            name_canv = Canvas(tab2, width=396, height=40, bg='white', relief='raised')
            Right_canv.create_window(220, 112, window=name_canv)

            name_textF = Entry(tab2, width=34, font=(20))
            name_textF.pack(fill=X, pady=10)
            Right_canv.create_window(220, 112, window=name_textF)

            def newContact():
                sourcekey = pickle.load(open("./store/contact.dat", "rb"))
                # print list
                print("Find Item in List")
                inputes = str(name_textF.get())
                name_textF.delete(0, END)
                try:
                    sourcekey.pop(inputes)
                    new_Profile_name = sourcekey
                    pickle.dump(new_Profile_name, open("./store/contact.dat", "wb"))

                except Exception as e:
                    msgs.insert(END, "Error : " + str(e))
                    print(e)

            button3 = Button(tab2, width=20, text=' Delete ',   command=newContact)
            button3.pack(pady=10)
            Right_canv.create_window(220, 150, window=button3)

            # creating a function
            def enter_function(event):
                button3.invoke()

            # going to bind main window with enter key...
            root.bind('<Return>', enter_function)

        saveContact()

    def viewing():
        #import viewContact as V
        #V.viewSource()

        frame = Frame(tab3)
        sc = Scrollbar(frame)
        ss = Scrollbar(frame, orient=HORIZONTAL)
        msgs = Listbox(frame, width=80, height=27, yscrollcommand=sc.set, xscrollcommand=ss.set)
        sc.pack(side=RIGHT, fill=Y)
        ss.pack(side=BOTTOM, fill=X)
        msgs.pack(side=LEFT, fill=BOTH, pady=10)
        sc.config(command=msgs.yview)
        ss.config(command=msgs.xview)
        # ss.config(command=msgs.xview)
        frame.pack(side=RIGHT, padx=5, pady=5)

        def viewSource():
            contact = pickle.load(open("./store/contact.dat", "rb"))
            try:
                for p_id, p_app in contact.items():
                    print("\nPerson ID:", p_id)
                    # msgs.insert(END, "Person ID: " + str(p_id))

                    for key, p_date in p_app.items():
                        print("\nPerson App:", key)
                        # msgs.insert(END, "Person App: " + str(p_date))

                        for key1, record in p_date.items():
                            print("\nRecord Created:", key1)
                            # msgs.insert(END, "Record Created: " + str(record))

                            for key1 in range(len(record)):
                                L = ['\nUser : ', 'Application : ', 'User ID : ', 'User Pass : ']
                                print(str(L[key1]) + str(record[key1]))
                                msgs.insert(END, str(L[key1]) + str(record[key1]))
                    msgs.insert(END, "----------------------------------------------------------------")

            except Exception as e:
                msgs.insert(END, "Error : " + str(e))
                print(e)


        viewSource()

    def searching():
        #import searchContact as S
        #S.saveContact()

        frame = Frame(tab4)
        sc = Scrollbar(frame)
        ss = Scrollbar(frame, orient=HORIZONTAL)
        msgs = Listbox(frame, width=80, height=15, yscrollcommand=sc.set, xscrollcommand=ss.set)
        sc.pack(side=RIGHT, fill=Y)
        ss.pack(side=BOTTOM, fill=X)
        msgs.pack(side=LEFT, fill=BOTH, pady=10)
        sc.config(command=msgs.yview)
        ss.config(command=msgs.xview)
        # ss.config(command=msgs.xview)
        frame.pack()

        Right_canv = Canvas(tab4, width=490, height=175, borderwidth=2, highlightthickness=2, bg='gray90', relief='raised')
        Right_canv.pack(side=RIGHT, padx=5, pady=5)

        def saveContact():

            # Titel_canv = tk.Canvas(root, width=396, height=40, bg='gray90', relief='raised')
            # Right_canv.create_window(225, 22, window=Titel_canv)
            Titel = Label(tab4, font=('helvetica', 12, 'bold'), text="Enter Your Account Details")
            Right_canv.create_window(220, 22, window=Titel)

            # Name of Account User
            name = Label(tab4, font=('helvetica', 12, 'bold'), text="Name of Account User")
            name.pack(fill=X, pady=5)
            Right_canv.create_window(220, 50, window=name)

            name_canv = Canvas(tab4, width=396, height=40, bg='white', relief='raised')
            Right_canv.create_window(220, 88, window=name_canv)

            name_textF = Entry(tab4, width=34, font=(20))
            name_textF.pack(fill=X, pady=10)
            Right_canv.create_window(220, 88, window=name_textF)

            def searchSourcs():
                name = pickle.load(open("./store/contact.dat", "rb"))
                print("Find Item in List")
                inputes = str(name_textF.get())
                msgs.insert(END, "Account User - " + str(inputes))
                msgs.insert(END, "Details : ")
                name_textF.delete(0, END)
                try:
                    D = name[inputes]

                    for id, info in D.items():
                        print("\nEmployee ID:", id)
                        # msgs.insert(END, "\t\tDetails: Person App: " + str(id))

                        for key1, record in info.items():
                            print("\n\t\t  Person App:", key1)

                            for key in range(len(record)):
                                L = ['\n\t\t\t              User : ', '\t\t\t              Application : ',
                                     '\t\t\t              User ID : ', '\t\t\t              User Pass : ']
                                print(str(L[key]) + str(record[key]))
                                msgs.insert(END, str(L[key]) + str(record[key]))

                except Exception as e:
                    msgs.insert(END, "Error : " + str(e))
                    print(e)

            button3 = Button(tab4, text=' Search ', command=searchSourcs)
            button3.pack(pady=10)
            Right_canv.create_window(220, 125, window=button3)

            # creating a function
            def enter_function(event):
                button3.invoke()

            # going to bind main window with enter key...
            root.bind('<Return>', enter_function)
        saveContact()

    home_button = tk.Button(root, text=' Home ', command=home, width=11, bg='#ff4040', fg='white', font=('helvetica', 12, 'bold'))
    Side_canv.create_window(66, 25, window=home_button)

    add_button = tk.Button(root, text=' Add Content ', command=adding, width=11, bg='#fd0e35', fg='white', font=('helvetica', 12, 'bold'))
    Side_canv.create_window(66, 65, window=add_button)

    view_button = tk.Button(root, text=' View Info ', command=viewing, width=11, bg='#3b43d6', fg='white', font=('helvetica', 12, 'bold'))
    Side_canv.create_window(66, 145, window=view_button)

    del_button = tk.Button(root, text=' Delete Info ', command=deleting, width=11, bg='#002147', fg='white', font=('helvetica', 12, 'bold'))
    Side_canv.create_window(66, 105, window=del_button)

    search_button = tk.Button(root, text=' Search Info ', command=searching, width=11, bg='#ff4040', fg='white', font=('helvetica', 12, 'bold'))
    Side_canv.create_window(66, 185, window=search_button)
    close_button = tk.Button(root, text=' Close ', command=quit, width=11, bg='red', fg='white',
                             font=('helvetica', 12, 'bold'))
    Side_canv.create_window(66, 418, window=close_button)

    root.mainloop()

if C == 'a':
    try:
        exit()
    except EXCEPTION as e:
        MAINVIEW()
else:
    MAINVIEW()