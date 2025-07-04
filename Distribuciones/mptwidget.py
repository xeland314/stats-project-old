# ------------------------------------------------------
# -------------------- mptwidget.py --------------------
# ------------------------------------------------------

from PyQt5.QtWidgets import (
    QVBoxLayout, 
    QWidget
)
from matplotlib.backends.backend_qt5agg import FigureCanvas
from matplotlib.figure import Figure
   
class MptWidget(QWidget):
    
    def __init__(self, parent = None):

        QWidget.__init__(self, parent)
        self.canvas = FigureCanvas(Figure())
        vertical_layout = QVBoxLayout()
        vertical_layout.addWidget(self.canvas)
        self.canvas.axes = self.canvas.figure.add_subplot(111, frameon=False)
        self.setLayout(vertical_layout)
        self.canvas.axes.set_axis_off()
