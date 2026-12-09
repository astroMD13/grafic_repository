from PyQt5.QtWidgets import *
import sys
from PyQt5 import uic, QtGui
from PyQt5.QtGui import QFont

def e_numero(texto):
    try:
        float(texto)
        return True
    except ValueError:
        pass
        return False

class Gui(QMainWindow):
    def __init__(self):
        super(Gui, self).__init__()
        uic.loadUi("interface.ui", self)
        self.show()
        fonte = QFont("Arial", 16)  # ("Nome da Fonte", Tamanho)
        self.textEdit.setFont(fonte)
        self.label.setFont(fonte)

        self.bt_cf.clicked.connect(self.cf)
        self.bt_fc.clicked.connect(self.fc)
        self.bt_ck.clicked.connect(self.ck)
        self.bt_kc.clicked.connect(self.kc)
        self.bt_kf.clicked.connect(self.kf)
        self.bt_fk.clicked.connect(self.fk)

    def cf(self):
        cels = self.textEdit.toPlainText()
        if cels != "" and self.e_numero(cels):
            cels=float(cels)
            fare = round(cels*1.8+32)
            self.label.setText(str(fare)+"ºF")
    def fc(self):
        fare = self.textEdit.toPlainText()
        if fare != "" and self.e_numero(fare):
            fare=float(fare)
            cels = round((fare-32)/1.8)
            self.label.setText(str(cels)+"ºC")
    def ck(self):
        cels = self.textEdit.toPlainText()
        if cels != "" and self.e_numero(cels):
            cels=float(cels)
            kelv = round(cels+273.15)
            self.label.setText(str(kelv)+"K")
    def kc(self):
        kelv = self.textEdit.toPlainText()
        if kelv != "" and self.e_numero(kelv):
            kelv=float(kelv)
            cels = round(kelv-273.15)
            self.label.setText(str(cels)+"ºC")
    def kf(self):
        kelv = self.textEdit.toPlainText()
        if kelv != "" and self.e_numero(kelv):
            kelv=float(kelv)
            fare = round((kelv-273.15)*1.8 + 32)
            self.label.setText(str(fare)+"ºF")
    def fk(self):
        fare = self.textEdit.toPlainText()
        if fare != "" and self.e_numero(fare):
            fare=float(fare)
            kelv = round((fare-32)/1.8 + 273.15)
            self.label.setText(str(kelv)+"ºC")
    def e_numero(self,texto):
        try:
            float(texto)
            self.label.setStyleSheet("color: black;")
            return True
        except ValueError:
            self.label.setStyleSheet("color: red;")
            self.label.setText("Escreva um número não letras ")
            pass
            return False

if __name__ == "__main__":
    app = QApplication(sys.argv)
    gui = Gui()
    sys.exit(app.exec_())