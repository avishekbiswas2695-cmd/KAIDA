from googlesearch import *
from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
from tkinter import *
import pyttsx3 as pp
import datetime
import webbrowser
import wikipedia
import os
import random
import speech_recognition as sr
import threading
import pyowm
import requests
import sys
import bs4
from bs4 import BeautifulSoup as soup
from urllib.request import urlopen

#Dictionary Making
STOP = ["bye", "BYE", "Bye", "Stop Your Self",
        "Close FRIDAY", "close friday", "Close Friday",
        "close FRIDAY", "Bye Bye", "Bye-Bye", "close Friday", "bye bye"]
FB = ["open Facebook", "open FaceBook", "open FB", "open fb", "open FACEBOOK",
      "open facebook", "open facebook.com", "open Facebook.com", "open FaceBook.com",
      "open FACEBOOK.com", "open facebook.Com", "open Facebook.Com",
      "open FaceBook.Com", "open FACEBOOK.Com", "open facebook.COM",
      "open Facebook.COM", "open FaceBook.COM", "open FACEBOOK.COM"]
gd = ['good night', 'Good Night', 'Good night', 'good Night', 'gud ni8', 'good Ni8',
      'GD Ni8', 'gd nit', 'night', 'good night bye']
engine = pp.init()
voices = engine.getProperty('voices')
#print(voices)
engine.setProperty('voice', voices[0].id)

#NEWS Google
def NewsFromgoogle():
    news_url = "https://news.google.com/news/rss"
    Client = urlopen(news_url)
    xml_page = Client.read()
    Client.close()

    soup_page = soup(xml_page, "xml")
    news_list = soup_page.findAll("item")
    # Print news title, url and publish date
    for news in news_list:
        tit = news.title.text
        lik = news.link.text
        pub = news.pubDate.text
        sixty = "-" * 60
        print(tit)
        speak(tit)
        print(lik)
        #speak(lik)
        print(pub)
        #speak(pub)
        print(sixty)
        #speak(sixty)

#Help Line
def help():
    T2 = 'cmd /c "python ./help.py"'
    os.system('cmd /c '+T2)

#Calculator
def cal():
    T1 = 'cmd /c "python ./calculator.py"'
    os.system('cmd /c ' + T1)

#FRIDAYtor
def fridaytor():
    T3 = 'cmd /c "python ./FRIDAYtor.py"'
    os.system('cmd /c ' + T3)


#FRIDAYZER Browser
def FRIDAYZER():
    T4 = 'cmd /c "python ./FRIDAYZER.py"'
    os.system('cmd /c ' + T4)

#HACK TOOL
def hackTool():
    T7 = 'cmd /c "python ./Hrook.py"'
    os.system('cmd /c ' + T7)

#FRIDAY MEMORIZER TOOL
def memo():
    T7memo = 'cmd /c "python ./passMemorizer.py"'
    os.system('cmd /c ' + T7memo)

#NEWS BBC
def NewsFromBBC():
    # BBC news api
    main_url = " https://newsapi.org/v1/articles?source=bbc-news&sortBy=top&apiKey=0d3b61320cd04dbb8452b1c84f92de8b"

    # fetching data in json format
    open_bbc_page = requests.get(main_url).json()

    # getting all articles in a string article
    article = open_bbc_page["articles"]

    # empty list which will
    # contain all trending news
    results = []

    for ar in article:
        results.append(ar["title"])

    for i in range(len(results)):
        # printing all trending news
        print(i + 1, results[i])
        speak(results[i])

    # Driver Code

#getting current City Location
def currentLoc():
    res = requests.get('https://ipinfo.io/')
    dat = res.json()
    city = dat['city']
    #speak(city)
    return city

#Basic Weather working and finding current location
def cityLoc():
    city = currentLoc()
    owm = pyowm.OWM("481055d471d6d4a2ab9e90d910c19e70")
    location = owm.weather_at_place(city)
    weather = location.get_weather()
    return weather

#Getting Temperature of your current location
def tempeLoc():
    weather = cityLoc()
    temp = weather.get_temperature('celsius')
    val = temp['temp']
    speak("current temperature in your city is %s" %val + " Degree Celsius")
    return val

#Getting Humidity %
def humidLoc():
    weather = cityLoc()
    humidity = weather.get_humidity()
    speak("The humidity is %s" %humidity + "%")
    return humidity

#Getting Atmospheric Pressure
def atmPresLoc():
    weather = cityLoc()
    pressure = weather.get_pressure()
    speak("Current Atmospheric Pressure is %s" %pressure['press'] + "h p a")
    return pressure['press']

#Getting Cloud status
def cloudLoc():
    city = currentLoc()
    weather = cityLoc()
    clouds = weather.get_clouds()
    speak("Cloud ceiling across %s" %city +" is %s thousand feet" %clouds)
    return clouds

#Getting weather Status
def statLoc():
    weather = cityLoc()
    status = weather.get_status()
    speak("There is %s" %status +" in yor city.")
    return status

#Time Reporting
def timing():
    strTime = datetime.datetime.now().strftime("%H:%M:%S")
    speak("current time is ")
    speak(f" {strTime}")
    return "current time is " + strTime

#Calling date
def dated():
    strTimeT = datetime.datetime.now().strftime("%A %B %d, %Y")
    speak("Today's Date is ")
    speak(f" {strTimeT}")
    return "Today's Date is " + strTimeT

#Greeting with all info regarding weather and date and time
def wdt():
    dated()
    timing()
    tempeLoc()
    statLoc()
    humidLoc()
    atmPresLoc()
    cloudLoc()
    speak("Now i am ready for you")

#Speaking Audio
def speak(word):
    engine.say(word)
    engine.runAndWait()

#Wishing me
def wishMe():
    speak("initializing all processes and protocols")
    speak("loading all data's from drive")

    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning Sir..!")
        wdt()

    elif hour>=12 and hour<18:
        speak("Good Afternoon Sir..!")
        wdt()

    else:
        speak("Good Evening Sir..!")
        wdt()

    speak("Hello...! I am FRIDAY Your Virtual Assistant. Please tell me how can I help you?")

bot = ChatBot("My Bot")
convo = [
    'hello',
    'hi Sir..!',
    'what is your name ?',
    "My name is FRIDAY",
    "who is your creator?",
    "I was created by Avishek.",
    'how are you ?',
    'I am doing great these days.',
    'Thank You..!',
    'Then Bye Bye',
    'In which city you live ?',
    'I live in Kolkata.',
    'In which language do you talk ?',
    'I mostly talk in English.',
    'What is your gender?',
    'My gender is Uni.',
    'Do You like to chat with me?',
    'Yes..!! Very much.',
    'What is your Version?',
    'My Version is 1.2',
    'Can I Get Your Phone Number?',
    "100.. Oops.....!! I don't have a Phone Number",
    'What are you doing now?',
    "I'm talking to a cool buddy.",
    'How much do you like me?',
    'I like you "More than you think".',
    'What do you think about AI?',
    'No complaints from me,artificial intelligence is the only kind I have.',
    'Are You a Robot?',
    "I'm more like a concierge, navigator, and best friend rolled together.",
    'Are you a human?',
    "You can be the person. I'll be your Assistant.",
    'Am I a good person?',
    'Well, I like you.',
    'Tell me a secret.',
    'Ok, but keep it to yourself. Sometimes I just pretend to understand sarcasm.',
    'do You know Google?',
    'It is a pretty smart Search Engine. (www.google.com) ',
    'open YouTube',
    'Please wait. I am opening YouTube.',
    'Bye',
    'See You soon. Bye Sir.',
    'open inzento',
    'Please wait. I am opening Inzento IT Educare Private Limited Website.',
    'open google',
    'Please wait. I am opening Google.',
    'play music',
    'Please wait. I am playing Music For You.',
    'time please',
    'According to me ',
    "today's date",
    "According to the calender ",
    'current temperature',
    'Sir Please wait a minute... Analysing the temperature... ',
    "what's the stat",
    'Sir Please wait a moment... I am showing the weather status. ',
    'humidity in atmosphere',
    'Sir Please wait a moment..., I am analysing the atmospheric humidity ',
    'atmospheric pressure',
    'Sir Please wait a moment...,  Analysing the atmospheric pressure... ',
    'cloud status',
    'Sir, I analysed it. But wait a moment, I am showing you the cloud status.',
    'open arduino',
    'Please wait. I am opening Arduino.',
    'open cmd',
    'Please wait. I am opening Command Prompt.',
    'open my favourite videos on YouTube',
    'wait I am opening videos',
    'search from google',
    'searching your query from google.',
    'search from YouTube',
    'searching your Video from YouTube.',
    'open facebook',
    'Please wait. I am opening Facebook.',
    'current location',
    'Accessing My current location... Please wait..',
    'good night',
    'Good Night Sir',
    'cmd#',
    'Running Command... Please wait...',
    'cmd$',
    'Please wait... Running Command...',
    'calculator',
    'opening calculator',
    "what's up",
    'Just doing my thing',
    'joke',
    'Wait.. Let me remember...',
    'news feed',
    'Let me check NEWS for Today. Please Wait....',
    'BBC news',
    'Let me check BBC NEWS for Today. Please Wait....',
    'help',
    'Opening Help Desk.. Please Wait..',
    'wikipedia'+' ',
    'please wait for wikipedia..',
    'fridaytor',
    'opening fridaytor',
    'fridayzer',
    'opening FRIDAYZER Browser',
    'hack',
    'opening Hack Tool. please wait...',
    'memo',
    'opening FRIDAY Memorizer. please wait...',
    'wiki',
    'opening Wiki Tool'
]
trainer = ListTrainer(bot)
trainer.train(convo)

main = Tk()
main.geometry("500x650")
main.title("FRIDAY")
main.iconbitmap('./logo/logofriday.ico')
img = PhotoImage(file="./logo/logo.png")
photoL = Label(main, image=img)
photoL.pack(pady=5)

#wishing me greetings
wishMe()

#Take Query it tke query from user and convert to string
def takeQuery():
    r = sr.Recognizer()
    with sr.Microphone() as m:
        print("Sir...! What is my next task?")
        speak('Sir.. What else do you want to know from me?')
        r.pause_threshold = 1
        audio = r.listen(m)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You : {query}\n")
        textF.delete(0, END)
        textF.insert(0, query)
        ask_from_bot()
    except EXCEPTION as e:
        print(e)
        print("Say that again please...")
        return quit()
    #Extra
    return query

def ask_from_bot():

    print("clicked")
    query = textF.get()
    answer_from_bot = bot.get_response(query)
    msgs.insert(END, "( You ) : " + query)
    print(type(answer_from_bot))
    msgs.insert(END, "( FRIDAY ) : " + str(answer_from_bot))
    speak(answer_from_bot)
    textF.delete(0, END)
    msgs.yview(END)

    if 'open YouTube' in query:
        webbrowser.open("www.youtube.com")
    elif 'wikipedia' in query:
            speak('Searching Wikipedia...')
            msgs.insert(END, "( FRIDAY ) : " + 'Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            msgs.insert(END, "( FRIDAY ) : " + 'According to Wikipedia')
            msgs.insert(END, "( FRIDAY ) : " + str(results))
            print(results)
            speak(results)
            speak('Task Complete')
            speak('Sir...! What is my next task?')
    elif 'open inzento' in query:
        webbrowser.open("www.inzento.co.in")
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'search from google' in query:
        new = 2
        query = query.replace("search from google", "")
        webbrowser.open("http://www.google.com/?#q=" + query, new=new)
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'search from YouTube' in query:
        new = 2
        query = query.replace("search from YouTube", "")
        webbrowser.open("http://www.youtube.com/results?search_query="+query, new=new)
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif query in FB:
        webbrowser.open("www.facebook.com")
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'open google' in query:
        webbrowser.open("www.google.com")
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'cmd#' in query:
        query = query.replace("cmd#", "")
        os.system('cmd /k '+query)
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'cmd$' in query:
        query = query.replace("cmd$", "")
        os.system('cmd /c '+query)
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'open my favourite videos on youtube' in query:
        webbrowser.open("https://www.youtube.com/watch?v=0NhiNqI0SFs&list=RDMM0NhiNqI0SFs&start_radio=1")
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'play music' in query:
        music_dir = 'G:\\Backup\\song'
        songs = os.listdir(music_dir)
        print(songs)
        d = random.choice(songs)
        os.startfile(os.path.join(music_dir, d))
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'time please' in query:
        vsl = timing()
        msgs.insert(END, vsl)
        speak('Sir.. What else do you want to know?')
    elif "today's date" in query:
        val = dated()
        msgs.insert(END, val)
        speak('Sir.. What else do you want to know?')
    elif 'current temperature' in query:
        val = tempeLoc()
        msgs.insert(END, "current temperature in your city is " + str(val) + " Degree Celsius")
        speak('Sir.. What else do you want to know?')
    elif "what's the stat" in query:
        val = statLoc()
        msgs.insert(END, "There is " + str(val) + " in yor city.")
        speak('Sir.. What else do you want to know?')
    elif 'humidity in atmosphere' in query:
        val = humidLoc()
        msgs.insert(END, "The humidity is " + str(val) + "%")
        speak('Sir.. What else do you want to know?')
    elif 'atmospheric pressure' in query:
        val = atmPresLoc()
        msgs.insert(END, "Current Atmospheric Pressure is " + str(val) + " hpa")
        speak('Sir.. What else do you want to know?')
    elif 'cloud status' in query:
        city = currentLoc()
        val = cloudLoc()
        msgs.insert(END, "Cloud ceiling across " + str(city) + " is " + str(val) + " thousand feet")
        speak('Sir.. What else do you want to know?')
    elif 'current location' in query:
        city = currentLoc()
        speak("My Current Location is %s" %city)
        msgs.insert(END, "( FRIDAY ) : " + "My Current Location is " + str(city))
        speak('Sir.. What else do you want to know?')
    elif 'open arduino' in query:
        codePath = "C:\\Program Files (x86)\\Arduino\\arduino.exe"
        os.startfile(codePath)
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'calculator' in query:
        #cal()
        t2 = threading.Thread(target=cal)
        t2.start()
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'BBC news' in query:
        try:
            # function call
            NewsFromBBC()

        except Exception as e:
            print(e)
    elif 'help' in query:
        try:
            # function call
            #help()
            t1 = threading.Thread(target=help)
            t1.start()
            speak('Task Complete')
            speak('Sir...! What is my next task?')

        except Exception as e:
            print(e)
    elif 'fridaytor' in query:
        try:
            # function call
            #fridaytor()
            t2 = threading.Thread(target=fridaytor)
            t2.start()
            speak('Task Complete')
            speak('Sir...! What is my next task?')

        except Exception as e:
            print(e)
    elif 'fridayzer' in query:
        try:
            # function call
            #FRIDAYZER()
            fridayZER = threading.Thread(target=FRIDAYZER)
            fridayZER.start()
            speak('Task Complete')
            speak('Sir...! What is my next task?')

        except Exception as e:
            print(e)
    elif 'hack' in query:
        try:
            # function call
            #FRIDAYZER()
            hack12 = threading.Thread(target=hackTool)
            hack12.start()
            speak('Task Complete')
            speak('Sir...! What is my next task?')

        except Exception as e:
            print(e)
    elif 'wiki' in query:
            try:
                # function call
                wikito = threading.Thread(target=wikitol)
                wikito.start()
                speak('Task Complete')
                speak('Sir...! What is my next task?')

            except Exception as e:
                print(e)

    elif 'memo' in query:
        try:
            # function call
            #FRIDAYZER()
            memo12 = threading.Thread(target=memo)
            memo12.start()
            speak('Task Complete')
            speak('Sir...! What is my next task?')

        except Exception as e:
            print(e)
    elif 'news feed' in query:
        try:
            # function call
            NewsFromgoogle()

        except Exception as e:
            print(e)
    elif 'open cmd' in query:
        codePath = "C:\\WINDOWS\\system32\\cmd.exe"
        os.startfile(codePath)
        speak('Task Complete')
        speak('Sir...! What is my next task?')
    elif 'joke' in query:
        res = requests.get('https://icanhazdadjoke.com/', headers={"Accept": "application/json"})
        if res.status_code == requests.codes.ok:
            speak(str(res.json()['joke']))
        else:
            speak('oops!I ran out of jokes')
    elif query in STOP:
        sys.exit()
    elif query in gd:
        sys.exit()

frame = Frame(main)
sc = Scrollbar(frame)
msgs = Listbox(frame, width=80, height=20, yscrollcommand=sc.set)
sc.pack(side=RIGHT, fill=Y)
msgs.pack(side=LEFT, fill=BOTH, pady=10)
sc.config(command=msgs.yview)
frame.pack()

#Creating Text Field
textF = Entry(main, font=("Verdana", 20))
textF.pack(fill=X, pady=10)

#Button
btn = Button(main, text="  Ask FRIDAY  ", bg='blue', fg='white', font=('helvetica', 15, 'bold'), command=ask_from_bot)
btn.pack()

#creating a function
def enter_function(event):
    btn.invoke()

#going to bind main window with enter key...
main.bind('<Return>', enter_function)

def repeatL():
    while True:
        takeQuery()
t = threading.Thread(target=repeatL)
t.start()
main.mainloop()