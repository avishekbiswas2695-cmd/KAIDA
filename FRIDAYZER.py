from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtWebEngineWidgets import *
import os
import sys

class MainWindow(QMainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("http://www.google.com"))

        self.setCentralWidget(self.browser)

        navtb = QToolBar("Navigation")
        navtb.setIconSize(QSize(19, 19))
        self.addToolBar(navtb)

        #Back Button
        back_btn = QAction(QIcon(os.path.join('icon', 'back.png')), "Back", self)
        back_btn.setStatusTip("Back to previous page")
        back_btn.triggered.connect(self.browser.back)
        navtb.addAction(back_btn)

        #Next Button
        next_btn = QAction(QIcon(os.path.join('icon', 'next.png')), "Forward", self)
        next_btn.setStatusTip("Forward to next page")
        next_btn.triggered.connect(self.browser.forward)
        navtb.addAction(next_btn)

        #Reload Button
        reload_btn = QAction(QIcon(os.path.join('icon', 'reload.png')), "Reload", self)
        reload_btn.setStatusTip("Reload")
        reload_btn.triggered.connect(self.browser.reload)
        navtb.addAction(reload_btn)

        #Home Button
        home_btn = QAction(QIcon(os.path.join('icon', 'home.png')), "Home", self)
        home_btn.setStatusTip("Home")
        home_btn.triggered.connect(self.navigate_home)
        navtb.addAction(home_btn)

        #URL SSL Lock
        navtb.addSeparator()
        self.httpsicon = QLabel() # Yes, really!
        self.httpsicon.setPixmap(QPixmap(os.path.join('icon', 'lock.png')))
        navtb.addWidget(self.httpsicon)

        # URL Bar
        self.urlbar = QLineEdit()
        self.urlbar.returnPressed.connect(self.navigate_to_url)
        navtb.addWidget(self.urlbar)

        #Cross Button
        stop_btn = QAction(QIcon(os.path.join('icon', 'cross.png')), "Stop", self)
        stop_btn.setStatusTip("Stop loading current page")
        stop_btn.triggered.connect(self.browser.stop)
        navtb.addAction(stop_btn)

        # About Button
        menu_btn = QAction(QIcon(os.path.join('icon', 'about.png')), "Home", self)
        menu_btn.setStatusTip("Home")
        menu_btn.triggered.connect(self.initUI)
        navtb.addAction(menu_btn)

        #URL Show
        self.browser.urlChanged.connect(self.update_urlbar)

        #Title & icon of Software
        self.show()
        self.setWindowTitle("FRIDAYZER")
        #self.iconbitmap('./logo/logofriday.ico')
        self.setWindowIcon(QIcon(os.path.join('icon', 'cosmo.png')))
        #self.setWindowIcon(QIcon("F.R.I.D.A.Y\\logo\\cosmo.png"))

    def initUI(self):

        buttonReply = QMessageBox.question(self, 'About', "Author: Avishek Biswas\nSoftware: FRIDAYZER (F.R.I.D.A.Y Browser)\nVersion: 1.1\nThis program is distributed in the hope that it will be useful,\n but WITHOUT ANY WARRANTY;\n Do you like FRIDAYZER ? ",
                                           QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if buttonReply == QMessageBox.Yes:
            print('Yes clicked.')
        else:
            print('No clicked.')

        self.show()

    def navigate_home(self):
        self.browser.setUrl(QUrl("http://www.google.com"))

    def navigate_to_url(self):#Does not receive the Url
        q = QUrl(self.urlbar.text())
        print(q.scheme())
        if q.scheme() == "":
            q.setScheme("http")
        self.browser.setUrl(q)

    def update_urlbar(self, q):
        print(q.scheme())
        if q.scheme() == 'https':
            #Secure SSL Lock
            self.httpsicon.setPixmap(QPixmap(os.path.join('icon', 'ssllock.png')))
        else:
            #Insecure Lock
            self.httpsicon.setPixmap(QPixmap(os.path.join('icon', 'lock.png')))

        self.urlbar.setText(q.toString())
        self.urlbar.setCursorPosition(0)

app = QApplication(sys.argv)
app.setApplicationName("FRIDAYZER")
app.setOrganizationName("FRIDAY")
app.setOrganizationDomain("www.inzento.co.in")
window = MainWindow()
window.show()
app.exec_()