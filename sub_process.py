import time
from PyQt6.QtCore import QThread, pyqtSignal

class SubProcess(QThread):
    update_value = pyqtSignal(int)

    def __init__(self,  distance, vel):
        super().__init__()
        self.distance = distance
        self.vel = vel
        self.cont = 0

    def run (self):
        while True:
            self.cont += 1
            self.update_value.emit(self.cont)
            time.sleep(1)