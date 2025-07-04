# ------------------------------------------------------
# ---------------------- main.py -----------------------
# ------------------------------------------------------
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUi
from PyQt5.QtGui import QIntValidator,QDoubleValidator

from matplotlib.backends.backend_qt5agg import (NavigationToolbar2QT as NavigationToolbar)

import numpy as np
from scipy import stats
import pandas as pd
import seaborn as sns

# Parámetros esteticos de seaborn
sns.set_palette("deep", desat=.6)
sns.set_context(rc={"figure.figsize": (12, 24)})

def binDist(n, p):
    # Graficando Binomial
    #name = "Binomial"
    binomial = stats.binom(n, p) # Distribución
    x = np.arange(binomial.ppf(0), binomial.ppf(1) + 1)
    fmp = binomial.pmf(x) # Función de Masa de Probabilidad
    Fp = binomial.cdf(x)
    #rango1 = [np.amin(x), np.amax(x),
    #          0, np.amax(fmp) + 0.05]
    #rango2 = [np.amin(x), np.amax(x) + 0.25,
    #          0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    #resumen = pd.DataFrame(resumen)
    #print(resumen)
    #
    #graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return resumen

class MatplotlibWidget(QMainWindow):

    def __init__(self):

        QMainWindow.__init__(self)

        loadUi("interfaz3.ui", self)

        self.setWindowTitle("Distribuciones Estadísticas")

        self.addToolBar(NavigationToolbar(self.MplWidget.canvas, self))
        self.addToolBar(NavigationToolbar(self.MplWidget2.canvas, self))
        self.useThis.clicked.connect(self.pressed)
        self.graficar.clicked.connect(self.pressed)
        self.graficar.clicked.connect(self.update_graph)
        self.graficar.clicked.connect(self.update_graph2)
        self.dato1.hide()
        self.dato2.hide()
        self.dato3.hide()
        self.dato4.hide()
        self.dato5.hide()
        self.info1.clear()
        self.info2.clear()
        self.info3.clear()
        self.info4.clear()
        self.probX.hide()
        self.graficar.hide()    

    # GRAFICAR FUNCION
    def update_graph(self):
        # Graficando Binomial
        n = 10
        p = 0.5
        name = "Binomial"
        binomial = stats.binom(n, p)  # Distribución
        x = np.arange(binomial.ppf(0), binomial.ppf(1) + 1)
        fmp = binomial.pmf(x)  # Función de Masa de Probabilidad
        Fp = binomial.cdf(x)
        rango1 = [np.amin(x), np.amax(x),
                  0, np.amax(fmp) + 0.05]
        rango2 = [np.amin(x), np.amax(x) + 0.25,
                  0, 1.02]
        # Imprimir datos:
        resumen = {'x': x, ' P(X = x) ': fmp, ' P(X \u2264 x) ': Fp}
        resumen = pd.DataFrame(resumen)
        #self.datosC.setText(str(resumen))
        self.MplWidget.canvas.axes.clear()
        # Gráfica de la Función de Masa de Probabilidad
        # self.MplWidget.canvas.axes.plot(x, fmp, '--')
        self.MplWidget.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
        self.MplWidget.canvas.axes.set_title('Distribución ' + name)
        self.MplWidget.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
        self.MplWidget.canvas.axes.set_xlabel('Valores')
        self.MplWidget.canvas.axes.axis(rango1)
        self.MplWidget.canvas.axes.grid(True)
        self.MplWidget.canvas.draw()

    def update_graph2(self):
        # Graficando Binomial
        n = 10
        p = 0.5
        name = "Binomial"
        binomial = stats.binom(n, p)  # Distribución
        x = np.arange(binomial.ppf(0), binomial.ppf(1) + 1)
        fmp = binomial.pmf(x)  # Función de Masa de Probabilidad
        Fp = binomial.cdf(x)
        rango1 = [np.amin(x), np.amax(x),
                  0, np.amax(fmp) + 0.05]
        rango2 = [np.amin(x), np.amax(x) + 0.25,
                  0, 1.02]
        # Imprimir datos:
        resumen = {'x': x, ' P(X = x) ': fmp, ' P(X \u2264 x) ': Fp}
        resumen = pd.DataFrame(resumen)
        #self.datosC.setText(str(resumen))

        self.MplWidget2.canvas.axes.clear()

        # Grafíca de la Función de probabilidad acumulada
        # self.MplWidget2.canvas.axes.plot(x, Fp, '--')
        self.MplWidget2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
        self.MplWidget2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
        self.MplWidget2.canvas.axes.set_ylabel('F(X \u2264 x)')
        self.MplWidget2.canvas.axes.set_xlabel('Valores')
        self.MplWidget2.canvas.axes.axis(rango2)
        self.MplWidget2.canvas.axes.grid(True)
        self.MplWidget2.canvas.draw()

    def pressed(self):  
        opcion = self.distribuciones.currentText()
        if opcion == "Ninguna":
            self.dato1.hide()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.hide()
            self.dato5.hide()
            self.info1.clear()
            self.info2.clear()
            self.info3.clear()
            self.info4.clear()
            self.probX.hide()
            self.graficar.hide()
            self.MplWidget.canvas.axes.clear()
            self.MplWidget2.canvas.axes.clear()
            self.datosC.clear()
        elif opcion == "Binomial":
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.show()
            self.dato5.show()
            self.probX.show()
            self.info1.show()
            self.info2.show()
            self.info4.show()
            self.graficar.show()
            self.dato1.setValidator(QIntValidator(1, 999))
            self.info1.setText("n: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info2.setText("p: ")
            self.info4.setText("x: ")
            n = int(self.dato1.text())
            p = float(self.dato2.text())
            if ((n == 0) and ((p >= 1) or (p <= 0))):
                self.alert1.setText("Ingrese un número diferente de 0")
                self.alert2.setText("Ingrese un número entre 0 y 1")
            elif (n == 0):
                self.alert1.setText("Ingrese un número diferente de 0")
                self.alert2.clear()
            elif ((p >= 1) or (p <= 0)):
                self.alert2.setText("Ingrese un número entre 0 y 1")
                self.alert1.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                resultado = binDist(n, p)
                resultado = pd.DataFrame(resultado)
                self.datosC.setText(str(resultado))
        elif opcion == "Poisson":
            self.dato2.hide()
            

app = QApplication([])
window = MatplotlibWidget()
window.show()
app.exec_()
