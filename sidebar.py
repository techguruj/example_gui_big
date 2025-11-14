from sidebar_gui_ui import Ui_MainWindow
from PySide6.QtWidgets import QMainWindow, QApplication, QPushButton

class MySidebar(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        
        self.pushButton.clicked.connect(self.swich_to_page1)
        self.pushButton_2.clicked.connect(self.swich_to_page2)
        self.pushButton_3.clicked.connect(self.swich_to_page3)
        self.pushButton_4.clicked.connect(self.swich_to_page4)
        self.pushButton_5.clicked.connect(self.swich_to_page5)

    def swich_to_page1(self):
        self.stackedWidget.setCurrentIndex(0)

    def swich_to_page2(self):
        self.stackedWidget.setCurrentIndex(1)

    def swich_to_page3(self):
        self.stackedWidget.setCurrentIndex(2)

    def swich_to_page4(self):
        self.stackedWidget.setCurrentIndex(3)

    def swich_to_page5(self):
        self.stackedWidget.setCurrentIndex(4)
