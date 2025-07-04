from CalcuEstadistica import CalcuEstadistica
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication
import sys 

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("icono.ico"))
    app.setStyle('Fusion')
    window = CalcuEstadistica()
    window.show()
    sys.exit(app.exec_())