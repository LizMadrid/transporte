import time
from PyQt6.QtCore import QThread, pyqtSignal

class SubProcess(QThread):
    update_value = pyqtSignal(int)

    def __init__(self,  distance, vel, t):
        super().__init__()
        self.distance = distance
        self.vel = vel
        self.cont = 0
        self.t = t

    def run (self):
        while self.cont <= 100:
            #self.cont += 1
            self.cont += round(100/(self.distance / self.vel))
            self.update_value.emit(self.cont)
            time.sleep(self.t)