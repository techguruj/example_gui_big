import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget
from sidebar import MySidebar   

app = QApplication(sys.argv)
window = MySidebar()
window.show()
app.exec()

