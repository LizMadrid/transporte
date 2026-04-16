import sys
import time
from PyQt6 import QtWidgets, uic, QtCore
from sub_process import SubProcess

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("main.ui",self)
        self.sub_process = None
        self.btn_start.clicked.connect(self.iniciar)

    def iniciar(self):
        try:
            distance = float(self.txt_distance.text())
            velocity = float(self.txt_vel.text())
            t = int(self.txt_time.text())
            print(distance,velocity)
            self.progress_bar.setValue(0)
            self.sub_process = SubProcess(distance, velocity, t)
            self.sub_process.update_value.connect(self.update_progress_bar)
            self.sub_process.start()

        except ValueError as error:
            print(error)

    def update_progress_bar(self, value):
        if value <= 100:        
            self.progress_bar.setValue(value)




app = QtWidgets.QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())        