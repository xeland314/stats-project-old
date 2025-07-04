# ------------------------------------------------------
# ---------------------- main.py -----------------------
# ------------------------------------------------------
from PyQt5.QtWidgets import*
from PyQt5.uic import loadUi

from matplotlib.backends.backend_qt5agg import (NavigationToolbar2QT as NavigationToolbar)

import numpy as np

from scipy import stats 
import seaborn as sns 
from math import factorial
import pandas as pd

#Parámetros esteticos de seaborn
sns.set_palette("deep", desat=.6)
sns.set_context(rc={"figure.figsize": (12, 24)})
     
class MatplotlibWidget(QMainWindow):
    
    def __init__(self):
        
        QMainWindow.__init__(self)

        loadUi("interfaz1.ui",self)

        self.setWindowTitle("Distribuciones Estadísticas")

        #self.inputData.clicked.connect(self.update_graph)
        self.addToolBar(NavigationToolbar(self.MplWidget.canvas, self))
        self.inputData2.clicked.connect(self.pressed)

    def pressed(self):
        num = self.distribuciones.currentText()

        if(num == "Poisson"):
            l = float(input("Ingrese el valor de \u03BB:"))
            res1 = poissonDist(l)
        elif(num == "Binomial"):
            N = int(input("Ingrese el valor de N: "))
            P = float(input("Ingrese el valor de P: "))
            res1 = binDist(N, P)
        elif(num == "Geométrica"):
            P = float(input("Ingrese el valor de P: "))
            res1 = geometricaDist(P)
        elif(num == "Hipergeométrica"):
            M = int(input("Ingrese el valor de M: "))
            n = int(input("Ingrese el valor de n: "))
            N = int(input("Ingrese el valor de N: "))
            res1 = hiperGeoDist(M, n, N)
        elif(num == "Bernoulli"):
            P = float(input("Ingrese el valor de P: "))
            res1 = bernoulliDist(P)
       
        
        #self.label.setText("X xor Y = " + str(xor) )

    #Distribuciones Discretas:
    def bernoulliDist(p):
        # Graficando Binomial
        name = "Bernoulli"
        bernoulli = stats.bernoulli(p)
        x = np.arange(-1, 3)
        fmp = bernoulli.pmf(x) # Función de Masa de Probabilidad
        Fp = bernoulli.cdf(x)
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  0, np.amax(fmp) + 0.05]
        rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
        #Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
        resumen = pd.DataFrame(resumen)
        print(resumen)
        #self.label_7.setText(resumen)
        #
        #update_graph(x, fmp, Fp, rango1, rango2, name)

    def poissonDist(parametro):
        # Graficando Poisson
        name = "Poisson"
        mu =  parametro # parametro de forma 
        poisson = stats.poisson(mu) # Distribución
        x = np.arange(poisson.ppf(0.0000001), poisson.ppf(0.999999))
        fmp = poisson.pmf(x) # Función de Masa de Probabilidad
        Fp = poisson.cdf(x) # Función de probabilidad acumulada
        rango1 = [np.amin(x) - 0.25,
                    np.amax(x) + 0.25, 0, np.amax(fmp) + 0.05]
        rango2 = [np.amin(x) - 0.25,
                    np.amax(x) + 0.25, 0, 1.02]
        #Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
        resumen = pd.DataFrame(resumen)
        print(resumen)
        #self.label_7.setText(resumen)
        #
        #update_graph(x, fmp, Fp, rango1, rango2, name)
        return 1

    def binDist(n, p):
        # Graficando Binomial
        name = "Binomial"
        binomial = stats.binom(n, p) # Distribución
        x = np.arange(binomial.ppf(0), binomial.ppf(1) + 1)
        fmp = binomial.pmf(x) # Función de Masa de Probabilidad
        Fp = binomial.cdf(x)
        rango1 = [np.amin(x), np.amax(x),
                  0, np.amax(fmp) + 0.05]
        rango2 = [np.amin(x), np.amax(x) + 0.25,
                  0, 1.02]
        #Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
        resumen = pd.DataFrame(resumen)
        print(resumen)
        #self.label_7.setText(resumen)
        #
        #update_graph(x, fmp, Fp, rango1, rango2, name)
        return 1

    def geometricaDist(p):
        # Graficando Binomial
        name = "Geométrica"
        P =  p # parametro de forma 
        geometrica = stats.geom(P) # Distribución
        x = np.arange(geometrica.ppf(0), geometrica.ppf(0.9999))
        fmp = geometrica.pmf(x) # Función de Masa de Probabilidad
        Fp = geometrica.cdf(x)
        rango1 = [np.amin(x) - 0.300, np.amax(x) + 0.050,
                  0, np.amax(fmp) + 0.05]
        rango2 = [np.amin(x) - 0.300, np.amax(x) + 0.250,
                  0, 1.02]
        #Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
        resumen = pd.DataFrame(resumen)
        print(resumen)
        #self.label_7.setText(resumen)
        #
        #update_graph(x, fmp, Fp, rango1, rango2, name)
        return 1

    def hiperGeoDist(M, n, N):
        # Graficando Binomial
        name = "Hipergeométrica"
        hipergeometrica = stats.hypergeom(M, n, N) # Distribución
        x = np.arange(0, n+1)
        fmp = hipergeometrica.pmf(x) # Función de Masa de Probabilidad
        Fp = hipergeometrica.cdf(x)
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  0, np.amax(fmp) + 0.05]
        rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.25,
                  0, 1.02]
        #Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
        resumen = pd.DataFrame(resumen)
        print(resumen)
        #self.label_7.setText(resumen)
        #
        #update_graph(x, fmp, Fp, rango1, rango2, name)
        return 1
        
    #GRAFICAR FUNCION
    def update_graph(self, x, fmp, Fp, rango1, rango2, name):
        #fig, (ax1,ax2) = self.MplWidget.canvas.subplots(1, 2)
        self.MplWidget.canvas.axes.clear()
        #Gráfica de la Función de Masa de Probabilidad
        self.MplWidget.canvas.ax1.plot(x, fmp, '--')
        self.MplWidget.canvas.ax1.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
        self.MplWidget.canvas.ax1.set_title('Distribución ' + name)
        self.MplWidget.canvas.ax1.set_ylabel('Probabilidad: F(X = x)')
        self.MplWidget.canvas.ax1.set_xlabel('Valores')
        self.MplWidget.canvas.ax1.axis(rango1)
        self.MplWidget.canvas.ax1.grid(True)
        #Grafíca de la Función de probabilidad acumulada
        #self.MplWidget.canvas.ax2.plot(x, Fp, '--')
        #self.MplWidget.canvas.ax2.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
        #self.MplWidget.canvas.ax2.set_title('Distribución ' + name + ' Acumulada')
        #self.MplWidget.canvas.ax2.set_ylabel('F(X \u2264 x)')
        #self.MplWidget.canvas.ax2.set_xlabel('Valores')
        #self.MplWidget.canvas.ax2.axis(rango2)
        #self.MplWidget.canvas.ax2.grid(True)
        #self.MplWidget.canvas.draw()
        

app = QApplication([])
window = MatplotlibWidget()
window.show()
app.exec_()
