# ------------------------------------------------------
# ---------------------- main.py -----------------------
# ------------------------------------------------------
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUi
from PyQt5.QtGui import QIntValidator, QDoubleValidator
from matplotlib.backends.backend_qt5agg import (NavigationToolbar2QT as NavigationToolbar)
import numpy as np
from scipy import stats
import pandas as pd
import seaborn as sns

# Parámetros esteticos de seaborn
sns.set_palette("deep", desat=.5)
sns.set_context(rc={"figure.figsize": (12, 24)})

class MatplotlibWidget(QMainWindow):

    def __init__(self):

        QMainWindow.__init__(self)

        loadUi("interfaz5.ui", self)

        self.setWindowTitle("Distribuciones Estadísticas")

        self.addToolBar(NavigationToolbar(self.plot1.canvas, self))
        self.addToolBar(NavigationToolbar(self.plot2.canvas, self))
        self.useThis.clicked.connect(self.menuDist)
        self.graficar.clicked.connect(self.menuDist)
        self.calcular.clicked.connect(self.menuDist)
        self.calcular2.clicked.connect(self.menuDist)
        self.dato1.hide()
        self.dato2.hide()
        self.dato3.hide()
        self.calculadora.hide()

    def catchComma(self, number):
        ans = False
        for i in range(0, len(number), 1):
            if number[i] == ',':
                ans = True or ans
            else:
                ans = False or ans
        return ans

    def plotProbContinueFunction(domain, rang1, rang2, axis1, axis2, name):
        # Gráfica de la Función de Masa de Probabilidad
        self.plot1.canvas.axes.clear()
        self.plot1.canvas.axes.plot(domain, rang1)
        self.plot1.canvas.axes.set_title('Distribución ' + name)
        self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
        self.plot1.canvas.axes.set_xlabel('Valores')
        self.plot1.canvas.axes.axis(axis1)
        self.plot1.canvas.axes.grid(True)
        self.plot1.canvas.draw()
        # Grafíca de la Función de probabilidad acumulada
        self.plot2.canvas.axes.clear()
        self.plot2.canvas.axes.plot(domain, rang2)
        self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
        self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
        self.plot2.canvas.axes.set_xlabel('Valores')
        self.plot2.canvas.axes.axis(axis2)
        self.plot2.canvas.axes.grid(True)
        self.plot2.canvas.draw()

    def plotProbDiscreteFunction(domain, rang1, rang2, axis1, axis2, name):
        # Gráfica de la Función de Masa de Probabilidad
        self.plot1.canvas.axes.clear()
        self.plot1.canvas.axes.vlines(domain, 0, rang1, colors='r', lw=5, alpha=0.5)
        self.plot1.canvas.axes.set_title('Distribución ' + name)
        self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
        self.plot1.canvas.axes.set_xlabel('Valores')
        self.plot1.canvas.axes.axis(axis1)
        self.plot1.canvas.axes.grid(True)
        self.plot1.canvas.draw()
        # Grafíca de la Función de probabilidad acumulada
        self.plot2.canvas.axes.clear()
        self.plot2.canvas.axes.vlines(domain, 0, rang2, colors='b', lw=5, alpha=0.5)
        self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
        self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
        self.plot2.canvas.axes.set_xlabel('Valores')
        self.plot2.canvas.axes.axis(axis2)
        self.plot2.canvas.axes.grid(True)
        self.plot2.canvas.draw()

    def printMoments(mean, var, skew, kurt):
        self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                  "Varianza:\t" + str(var) + "\n" +
                                  "Asimetría:\t" + str(skew) + "\n" +
                                  "Curtosis:\t" + str(kurt))

    def printTable(domain, rang1, rang2):
        #Imprimir datos:
        summary = {'X': domain, 'P(X=x)': rang1, 'P(X\u2264x)': rang2}
        summary = pd.DataFrame(summary)
        self.datosC.setText(str(summary))
        
        
    def menuDist(self):  
        opcion = self.distribuciones.currentText()
        if opcion == "Ninguna":
            self.calculadora.hide()
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            self.info1.clear()
            self.info2.clear()
            self.info3.clear()
            self.info4.clear()
            self.dato1.hide()
            self.dato2.hide()
            self.dato3.hide()
            self.probX.hide()
            self.probX2.hide()
            self.probX3.hide()
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            self.datosC.clear()
        elif opcion == "Binomial":
            self.calculadora.hide()
            # Reiniciar gráficas: 
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs:
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.hide()
            self.dato5.hide()
            self.info4.clear()
            self.dato1.setValidator(QIntValidator(1, 999))
            self.info1.setText("n: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info2.setText("p: ")
            if not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.setText("¡No ingrese comas!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡No ingrese comas!")
                self.alert1.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                n = int(self.dato1.text())
                p = float(self.dato2.text())
                if n == 0 and (p >= 1 or p <= 0):
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.setText("Ingrese un número entre 0 y 1")
                elif n == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.clear()
                elif p >= 1 or p <= 0:
                    self.alert2.setText("Ingrese un número entre 0 y 1")
                    self.alert1.clear()
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    # Graficando Binomial
                    name = "Binomial"
                    binomial = stats.binom(n, p) # Distribución
                    x = np.arange(binomial.ppf(0), binomial.ppf(1) + 1)
                    fmp = binomial.pmf(x) # Función de Masa de Probabilidad
                    Fp = binomial.cdf(x)
                    dominio = [np.amin(x), np.amax(x),
                              0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x), np.amax(x) + 0.25,
                              0, 1.02]
                    #Imprimir datos:
                    self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = binomial.stats(moments='mvsk')
                    self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    self.plotProbDiscreteFunction(x, fmp, Fp, dominio, rango, name)
                    #Calculadora:
                    self.calculadora.show()
        elif opcion == "Poisson":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas: 
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes: 
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar pantalla de datos:
            self.datosC.clear()
            # Inputs: 
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("\u03BB: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            else:
                try:
                    l = float(self.dato1.text())
                    self.alert1.clear()
                except Exception as e:
                    self.alert1.setText("¡Ingresa un número!" + str(e))
                if (l <= 0):
                    self.alert1.setText("Ingrese un número mayor que 0")
                else:
                    self.alert1.clear()
                    # Graficando Poisson
                    name = "Poisson"
                    poisson = stats.poisson(l) # Distribución
                    x = np.arange(poisson.ppf(0.0000001), poisson.ppf(0.999999))
                    fmp = poisson.pmf(x) # Función de Masa de Probabilidad
                    Fp = poisson.cdf(x) # Función de probabilidad acumulada
                    dominio = [np.amin(x) - 0.25, np.amax(x) + 0.25,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.25, np.amax(x) + 0.25,
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = poisson.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    #self.plot1.canvas.axes.plot(x, fmp, '--')
                    self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    # self.plot2.canvas.axes.plot(x, Fp, '--')
                    self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
                    
        elif opcion == "Geométrica I":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("p: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            else:
                try:
                    p = float(self.dato1.text())
                    self.alert1.clear()
                except Exception as e:
                    self.alert1.setText("¡Ingresa un número!" + str(e))
                if (p <= 0) or (p >= 1):
                    self.alert1.setText("Ingrese un número entre 1 y 0")
                else:
                    self.alert1.clear()
                    # Graficando Grométrica
                    name = "Geométrica I"
                    geometrica = stats.geom(p, 1) # Distribución
                    x = np.arange(geometrica.ppf(0.0001), geometrica.ppf(0.9999))
                    fmp = geometrica.pmf(x) # Función de Masa de Probabilidad
                    Fp = geometrica.cdf(x)
                    dominio = [np.amin(x) - 0.300, np.amax(x) + 0.050,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.300, np.amax(x) + 0.250,
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    self.plot1.canvas.axes.clear()
                    mean, var, skew, kurt = geometrica.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    # Gráfica de la Función de Masa de Probabilidad
                    #self.plot1.canvas.axes.plot(x, fmp, '--')
                    self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    # self.plot2.canvas.axes.plot(x, Fp, '--')
                    self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
        elif opcion == "Geométrica II":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("p: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            else:
                try:
                    p = float(self.dato1.text())
                    self.alert1.clear()
                except Exception as e:
                    self.alert1.setText("¡Ingresa un número!" + str(e))
                if (p <= 0) or (p >= 1):
                    self.alert1.setText("Ingrese un número entre 1 y 0")
                else:
                    self.alert1.clear()
                    # Graficando Grométrica
                    name = "Geométrica II"
                    geometrica = stats.geom(p) # Distribución
                    x = np.arange(geometrica.ppf(0.0001), geometrica.ppf(0.9999))
                    fmp = geometrica.pmf(x) # Función de Masa de Probabilidad
                    Fp = geometrica.cdf(x)
                    dominio = [np.amin(x) - 0.300, np.amax(x) + 0.050,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.300, np.amax(x) + 0.250,
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    self.plot1.canvas.axes.clear()
                    mean, var, skew, kurt = geometrica.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    # Gráfica de la Función de Masa de Probabilidad
                    #self.plot1.canvas.axes.plot(x, fmp, '--')
                    self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    # self.plot2.canvas.axes.plot(x, Fp, '--')
                    self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
        elif opcion == "Bernoulli":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs: 
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("p: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            else:
                try:
                    p = float(self.dato1.text())
                    self.alert1.clear()
                except Exception as e:
                    self.alert1.setText("¡Ingresa un número!" + str(e))
                if (p <= 0) or (p >= 1):
                    self.alert1.setText("Ingrese un número entre 1 y 0")
                else:
                    self.alert1.clear()
                    # Graficando Grométrica
                    name = "Bernoulli"
                    bernoulli = stats.bernoulli(p) # Distribución
                    x = np.arange(-1, 3)
                    fmp = bernoulli.pmf(x) # Función de Masa de Probabilidad
                    Fp = bernoulli.cdf(x)
                    dominio = [np.amin(x), np.amax(x),
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x), np.amax(x),
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = bernoulli.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    #self.plot1.canvas.axes.plot(x, fmp, '--')
                    self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    # self.plot2.canvas.axes.plot(x, Fp, '--')
                    self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
        elif opcion == "Binomial Negativa I":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs: 
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.show()
            self.dato5.show()
            self.info1.show()
            self.info2.show()
            self.info4.show()
            self.dato1.setValidator(QIntValidator(1, 999))
            self.info1.setText("k: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info2.setText("p: ")
            self.info4.setText("x: ")
            if not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.setText("¡No ingrese comas!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡No ingrese comas!")
                self.alert1.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                k = int(self.dato1.text())
                p = float(self.dato2.text())
                if k == 0 and (p >= 1 or p <= 0):
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.setText("Ingrese un número entre 0 y 1")
                elif k == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.clear()
                elif p >= 1 or p <= 0:
                    self.alert2.setText("Ingrese un número entre 0 y 1")
                    self.alert1.clear()
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    # Graficando Binomial Negativa
                    name = "Binomial Negativa I"
                    nbinomial = stats.nbinom(k, p, 1) # Distribución
                    x = np.arange(nbinomial.ppf(0.0001), nbinomial.ppf(0.9999) + 1)
                    fmp = nbinomial.pmf(x) # Función de Masa de Probabilidad
                    Fp = nbinomial.cdf(x)
                    dominio = (np.amin(x) - 0.1, np.amax(x) + 0.1,
                               0, np.amax(fmp) + 0.05)
                    rango = [np.amin(x), np.amax(x) + 0.25,
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = nbinomial.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    #self.plot1.canvas.axes.plot(x, fmp, '--')
                    self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    # self.plot2.canvas.axes.plot(x, Fp, '--')
                    self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
        elif opcion == "Binomial Negativa II":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs: 
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.show()
            self.dato5.show()
            self.info1.show()
            self.info2.show()
            self.info4.show()
            self.dato1.setValidator(QIntValidator(1, 999))
            self.info1.setText("k: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info2.setText("p: ")
            self.info4.setText("x: ")
            if not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.setText("¡No ingrese comas!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡No ingrese comas!")
                self.alert1.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                k = int(self.dato1.text())
                p = float(self.dato2.text())
                if ((k == 0) and ((p >= 1) or (p <= 0))):
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.setText("Ingrese un número entre 0 y 1")
                elif k == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.clear()
                elif p >= 1 or p <= 0:
                    self.alert2.setText("Ingrese un número entre 0 y 1")
                    self.alert1.clear()
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    # Graficando Binomial Negativa
                    name = "Binomial Negativa II"
                    nbinomial = stats.nbinom(k, p) # Distribución
                    x = np.arange(nbinomial.ppf(0.0001), nbinomial.ppf(0.9999) + 1)
                    fmp = nbinomial.pmf(x) # Función de Masa de Probabilidad
                    Fp = nbinomial.cdf(x)
                    dominio = [np.amin(x), np.amax(x),
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x), np.amax(x) + 0.25,
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = nbinomial.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    #self.plot1.canvas.axes.plot(x, fmp, '--')
                    self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    # self.plot2.canvas.axes.plot(x, Fp, '--')
                    self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
        elif opcion == "Hipergeométrica":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs:
            self.dato1.show()
            self.dato2.show()
            self.dato3.show()
            self.dato4.show()
            self.dato5.show()
            self.info1.show()
            self.info2.show()
            self.info3.show()
            self.info4.show()
            self.dato1.setValidator(QIntValidator(1, 999))
            self.info1.setText("n: ")
            self.dato2.setValidator(QIntValidator(1, 999))
            self.info2.setText("N: ")
            self.dato3.setValidator(QIntValidator(1, 999))
            self.info3.setText("M: ")
            self.info4.setText("x: ")
            if not self.dato1.text() and not self.dato2.text() and not self.dato3.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.setText("¡Ingrese un número!")
            elif not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.clear()
            elif not self.dato1.text() and not self.dato3.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
                self.alert3.setText("¡Ingrese un número!")
            elif not self.dato2.text() and not self.dato3.text():
                self.alert1.clear()
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
                self.alert3.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
                self.alert3.clear()
            elif not self.dato3.text():
                self.alert3.setText("¡Ingrese un número!")
                self.alert1.clear()
                self.alert2.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                self.alert3.clear()
                n = int(self.dato1.text())
                N = int(self.dato2.text())
                M = int(self.dato3.text())
                if n == 0 and N == 0 and M == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.setText("Ingrese un número diferente de 0")
                    self.datosC.clear()
                elif n == 0 and N == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.clear()
                    self.datosC.clear()
                elif N == 0 and M == 0:
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.setText("Ingrese un número diferente de 0")
                    self.alert1.clear()
                    self.datosC.clear()
                elif n == 0 and M == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert3.setText("Ingrese un número diferente de 0")
                    self.alert2.clear()
                    self.datosC.clear()
                elif n == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert3.clear()
                    self.alert2.clear()
                    self.datosC.clear()
                elif N == 0:
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.clear()
                    self.alert1.clear()
                    self.datosC.clear()
                elif M == 0:
                    self.alert3.setText("Ingrese un número diferente de 0")
                    self.alert2.clear()
                    self.alert1.clear()
                    self.datosC.clear()
                elif M < N and M < n:
                    self.alert2.setText("M \u2265 n")
                    self.alert3.setText("M \u2265 N")
                    self.alert2.clear()
                    self.datosC.clear()
                    self.plot1.canvas.axes.clear()
                elif M < n:
                    self.alert2.setText("M \u2265 n")
                    self.alert3.clear()
                    self.alert1.clear()
                    self.datosC.clear()
                    self.plot1.canvas.axes.clear()
                elif M < N:
                    self.alert3.setText("M \u2265 N")
                    self.alert1.clear()
                    self.alert2.clear()
                    self.datosC.clear()
                    self.plot1.canvas.axes.clear()
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    self.alert3.clear()
                    # Graficando Hipergeométrica: 
                    name = "Hipergeométrica"
                    hipergeometrica = stats.hypergeom(M, n, N) # Distribución
                    x = np.arange(0, n+1)
                    fmp = hipergeometrica.pmf(x) # Función de Masa de Probabilidad
                    Fp = hipergeometrica.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.25,
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = hipergeometrica.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    #self.plot1.canvas.axes.plot(x, fmp, '--')
                    self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    # self.plot2.canvas.axes.plot(x, Fp, '--')
                    self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
        elif opcion == "Normal":
            self.calculadora.hide()
            # Reiniciar gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.show()
            self.probX2.hide()
            self.probX3.hide()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs:
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.info1.show()
            self.info2.show()
            self.info4.show()
            self.dato1.setValidator(QDoubleValidator(-999.9999999, 999.9999999, 7))
            self.info1.setText("\u03BC: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info2.setText("\u03C3: ")
            self.info4.clear()
            self.dato4.hide()
            self.dato5.hide()
            if not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.setText("¡No ingrese comas!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡No ingrese comas!")
                self.alert1.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                m = float(self.dato1.text())
                s = float(self.dato2.text())
                if s <= 0:
                    self.alert2.setText("Ingrese un número mayor que 0")
                else:
                    self.info4.setText("x: ")
                    self.dato4.show()
                    self.dato5.show()
                    self.probX.show()
                    self.alert1.clear()
                    self.alert2.clear()
                    self.calcular.show()
                    # Graficando Binomial
                    name = "Normal"
                    normal = stats.norm(m, s)
                    x = np.linspace(normal.ppf(0.0001),
                                    normal.ppf(0.9999), 100)
                    fmp = normal.pdf(x) # Función de Masa de Probabilidad
                    Fp = normal.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                              0, np.amax(fmp) + 0.01]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = normal.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt))
                    # Gráfica de la Función de Masa de Probabilidad
                    self.plot1.canvas.axes.clear()
                    self.plot1.canvas.axes.plot(x, fmp)
                    #self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    self.plot2.canvas.axes.plot(x, Fp)
                    #self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        else:                  
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato5.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
                            limite = float(self.dato5.text())
                            if limite >= 1 or limite <= 0:
                                self.alert5.setText("¡Ingrese un número entre 0 y 1!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(normal.ppf(0.0001), normal.ppf(limite), 100)
                                    fp2 = normal.pdf(x2)
                                    self.plot1.canvas.axes.fill_betweenx(fp2, normal.ppf(limite), x2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(normal.ppf(limite), normal.pdf(normal.ppf(limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(normal.ppf(limite), limite, 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(normal.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(normal.ppf(1 - limite), normal.ppf(0.9999), 100)
                                    x3 = np.linspace(normal.ppf(0.0001), normal.ppf(limite), 100)
                                    fp2 = normal.pdf(x2)
                                    self.plot1.canvas.axes.fill_betweenx(fp2, normal.ppf(1 - limite), x2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(normal.ppf(1 - limite), normal.pdf(normal.ppf(1 - limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(normal.ppf(limite), limite, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(normal.ppf(1 - limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    x2 = np.linspace(normal.ppf(0.0001), normal.ppf(limite / 2), 100)
                                    x3 = np.linspace(normal.ppf(1 - limite / 2), normal.ppf(0.9999), 100)
                                    x4 = np.linspace(normal.ppf(0.0001), normal.ppf(limite), 100)
                                    fp2 = normal.pdf(x2)
                                    fp3 = normal.pdf(x3)
                                    self.plot1.canvas.axes.fill_betweenx(fp2, normal.ppf(limite / 2), x2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.fill_betweenx(fp3, normal.ppf(1 - (limite / 2)), x3, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(normal.ppf(limite / 2), normal.pdf(normal.ppf(limite / 2)), 'go', label='$X_{obs}$')
                                    self.plot1.canvas.axes.plot(normal.ppf(1 - limite / 2), normal.pdf(normal.ppf(1 - limite / 2)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(normal.ppf(limite), limite, 'go', label='$2P(X>|x|)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(normal.ppf(limite / 2)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        else:
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato4.setValidator(QDoubleValidator(-999.999, 999.999, 7))
                            limite = float(self.dato4.text())
                            if limite >= normal.ppf(0.9999) or limite <= normal.ppf(0.0001):
                                self.alert5.setText("¡Ingrese un número dentro de la funcion!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(normal.ppf(0.0001), limite, 100)
                                    fp2 = normal.pdf(x2)
                                    self.plot1.canvas.axes.fill_betweenx(fp2, limite, x2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, normal.pdf(limite), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(limite, normal.cdf(limite), 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(normal.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, normal.ppf(0.9999), 100)
                                    fp2 = normal.pdf(x2)
                                    self.plot1.canvas.axes.fill_betweenx(fp2, limite, x2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, normal.pdf(limite), 'go', label='$X_{obs}$')
                                    value = normal.cdf(limite)
                                    self.plot2.canvas.axes.plot(normal.ppf(1 - value), 1 - value, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(1 - normal.cdf(limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    value = normal.cdf(limite)
                                    if value < 0.5:
                                        x2 = np.linspace(normal.ppf(0.0001), normal.ppf(value), 100)
                                        x3 = np.linspace(normal.ppf(1 - value), normal.ppf(0.9999), 100)
                                        fp2 = normal.pdf(x2)
                                        fp3 = normal.pdf(x3)
                                        self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                        self.plot1.canvas.axes.fill_between(x3, fp3, facecolor='#ff007f')
                                        self.plot1.canvas.axes.plot(normal.ppf(value), normal.pdf(normal.ppf(value)), 'go', label='$X_{obs}$')
                                        self.plot1.canvas.axes.plot(normal.ppf(1 - value), normal.pdf(normal.ppf(1 - value)), 'go', label='$X_{obs}$')
                                        self.plot2.canvas.axes.plot(normal.ppf(2*value), 2 * value, 'go', label='$P(X>x)_{calc}$')
                                        self.plot1.canvas.draw()
                                        self.plot2.canvas.draw()
                                        self.dato5.setText(str(2*value))
                                    else:
                                        x2 = np.linspace(normal.ppf(0.0001), normal.ppf(1 - value), 100)
                                        x3 = np.linspace(normal.ppf(value), normal.ppf(0.9999), 100)
                                        fp2 = normal.pdf(x2)
                                        fp3 = normal.pdf(x3)
                                        self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                        self.plot1.canvas.axes.fill_between(x3, fp3, facecolor='#ff007f')
                                        self.plot1.canvas.axes.plot(normal.ppf(value), normal.pdf(normal.ppf(value)), 'go', label='$X_{obs}$')
                                        self.plot1.canvas.axes.plot(normal.ppf(1 - value), normal.pdf(normal.ppf(1 - value)), 'go', label='$X_{obs}$')
                                        self.plot2.canvas.axes.plot(normal.ppf(2 * (1 - value)),2 * (1 - value), 'go', label='$2P(X>|x|)_{calc}$')
                                        self.plot1.canvas.draw()
                                        self.plot2.canvas.draw()
                                        self.dato5.setText(str(2 * (1 - value)))
                        
        elif opcion == "Log Normal":
            self.calculadora.hide()
            # Reiniciar las gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar las alertas 
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs: 
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.show()
            self.dato5.show()
            self.info1.show()
            self.info2.show()
            self.info4.show()
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info1.setText("\u03BC: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info2.setText("\u03C3: ")
            self.info4.setText("x: ")
            #Control de datos:
            if not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.setText("¡No ingrese comas!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡No ingrese comas!")
                self.alert1.clear()
            else:
                try:
                    self.alert1.clear()
                    self.alert2.clear()
                    m = float(self.dato1.text())
                    s = float(self.dato2.text())
                except Exception as e:
                    self.alert1.setText(str(e))
                    self.alert2.setText(str(e))
                if s <= 0:
                    self.alert2.setText("Ingrese un número mayor que 0")
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    # Graficando Binomial
                    name = "Log-Normal"
                    logNormal = stats.lognorm(s, m)
                    x = np.linspace(logNormal.ppf(0),
                                    logNormal.ppf(0.9999), 100)
                    fmp = logNormal.pdf(x) # Función de Masa de Probabilidad
                    Fp = logNormal.cdf(x)
                    maxX = np.amax(fmp)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                              0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = logNormal.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    self.plot1.canvas.axes.plot(x, fmp)
                    #self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    self.plot2.canvas.axes.plot(x, Fp)
                    #self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX3.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        else:                  
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato5.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
                            limite = float(self.dato5.text())
                            if limite >= 1 or limite <= 0:
                                self.alert5.setText("¡Ingrese un número entre 0 y 1!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(logNormal.ppf(0.0001), logNormal.ppf(limite), 100)
                                    fp2 = logNormal.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(logNormal.ppf(limite), logNormal.pdf(logNormal.ppf(limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(logNormal.ppf(limite), limite, 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(logNormal.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(logNormal.ppf(1 - limite), logNormal.ppf(0.9999), 100)
                                    x3 = np.linspace(logNormal.ppf(0.0001), logNormal.ppf(limite), 100)
                                    fp2 = logNormal.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(logNormal.ppf(1 - limite), logNormal.pdf(logNormal.ppf(1 - limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(logNormal.ppf(limite), limite, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(logNormal.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        else:
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato4.setValidator(QDoubleValidator(-999.999, 999.999, 7))
                            limite = float(self.dato4.text())
                            if limite >= logNormal.ppf(0.9999) or limite <= logNormal.ppf(0.0001):
                                self.alert5.setText("¡Ingrese un número dentro de la funcion!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(logNormal.ppf(0.0001), limite, 100)
                                    fp2 = logNormal.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2,fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, logNormal.pdf(limite), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(limite, logNormal.cdf(limite), 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(logNormal.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, logNormal.ppf(0.9999), 100)
                                    fp2 = logNormal.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, logNormal.pdf(limite), 'go', label='$X_{obs}$')
                                    value = logNormal.cdf(limite)
                                    self.plot2.canvas.axes.plot(logNormal.ppf(1 - value), 1 - value, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(1 - logNormal.cdf(limite)))

        elif opcion == "Exponencial":
            self.calculadora.hide()
            #Reiniciar las gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            #Reiniciar las alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            #Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            #Limpiar tabla de datos:
            self.datosC.clear()
            #Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("\u03B2: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
            else:
                try:
                    beta = float(self.dato1.text())
                    self.alert1.clear()
                except Exception as e:
                    self.alert1.setText(str(e))
                if beta <= 0:
                    self.alert1.setText("Ingrese un número mayor que 0")
                else:
                    self.alert1.clear()
                    # Graficando exponencial
                    name = "Exponencial"
                    exponencial = stats.expon(beta)
                    x = np.linspace(exponencial.ppf(0),
                                    exponencial.ppf(0.9999), 100)
                    fmp = exponencial.pdf(x) # Función de Masa de Probabilidad
                    Fp = exponencial.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                              0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = exponencial.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    self.plot1.canvas.axes.plot(x, fmp)
                    #self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    self.plot2.canvas.axes.plot(x, Fp)
                    #self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX3.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        else:                  
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato5.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
                            limite = float(self.dato5.text())
                            if limite >= 1 or limite <= 0:
                                self.alert5.setText("¡Ingrese un número entre 0 y 1!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(exponencial.ppf(0.0001), exponencial.ppf(limite), 100)
                                    fp2 = exponencial.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(exponencial.ppf(limite), exponencial.pdf(exponencial.ppf(limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(exponencial.ppf(limite), limite, 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(exponencial.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(exponencial.ppf(1 - limite), exponencial.ppf(0.9999), 100)
                                    x3 = np.linspace(exponencial.ppf(0.0001), exponencial.ppf(limite), 100)
                                    fp2 = exponencial.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(exponencial.ppf(1 - limite), exponencial.pdf(exponencial.ppf(1 - limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(exponencial.ppf(limite), limite, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(exponencial.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        else:
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato4.setValidator(QDoubleValidator(-999.999, 999.999, 7))
                            limite = float(self.dato4.text())
                            if limite >= exponencial.ppf(0.9999) or limite <= exponencial.ppf(0.0001):
                                self.alert5.setText("¡Ingrese un número dentro de la funcion!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(exponencial.ppf(0.0001), limite, 100)
                                    fp2 = exponencial.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, exponencial.pdf(limite), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(limite, exponencial.cdf(limite), 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(exponencial.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, exponencial.ppf(0.9999), 100)
                                    fp2 = exponencial.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, exponencial.pdf(limite), 'go', label='$X_{obs}$')
                                    value = exponencial.cdf(limite)
                                    self.plot2.canvas.axes.plot(exponencial.ppf(1 - value), 1 - value, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(1 - exponencial.cdf(limite)))
        elif opcion == "Gamma":
            self.calculadora.hide()
            #Reiniciar las gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar las alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            #Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            #Inputs:
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.show()
            self.dato5.show()
            self.info1.show()
            self.info2.show()
            self.info4.show()
            self.dato1.setValidator(QDoubleValidator(0.0000001, 999.9999999, 7))
            self.info1.setText("\u03B1: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 999.9999999, 7))
            self.info2.setText("\u03B2: ")
            self.info4.setText("x: ")
            if not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.setText("¡No ingrese comas!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡No ingrese comas!")
                self.alert1.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                alfa = float(self.dato1.text())
                beta = float(self.dato2.text())
                if alfa <= 0 and beta <= 0:
                    self.alert1.setText("Ingrese un número mayor que 0")
                    self.alert2.setText("Ingrese un número mayor que 0")
                elif alfa <= 0:
                    self.alert1.setText("Ingrese un número mayor que 0")
                    self.alert2.clear()
                elif beta <= 0:
                    self.alert1.clear()
                    self.alert2.setText("Ingrese un número mayor que 0")                
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    # Graficando Gamma
                    name = "Gamma"
                    gamma = stats.gamma(alfa, scale = 1 / beta)
                    x = np.linspace(gamma.ppf(0.0001),
                                    gamma.ppf(0.9999), 100)
                    fmp = gamma.pdf(x) # Función de Masa de Probabilidad
                    Fp = gamma.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                              0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = gamma.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    self.plot1.canvas.axes.plot(x, fmp)
                    #self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    self.plot2.canvas.axes.plot(x, Fp)
                    #self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX3.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        else:                  
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato5.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
                            limite = float(self.dato5.text())
                            if limite >= 1 or limite <= 0:
                                self.alert5.setText("¡Ingrese un número entre 0 y 1!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(gamma.ppf(0.0001), gamma.ppf(limite), 100)
                                    fp2 = gamma.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(gamma.ppf(limite), gamma.pdf(gamma.ppf(limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(gamma.ppf(limite), limite, 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(gamma.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(gamma.ppf(1 - limite), gamma.ppf(0.9999), 100)
                                    x3 = np.linspace(gamma.ppf(0.0001), gamma.ppf(limite), 100)
                                    fp2 = gamma.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(gamma.ppf(1 - limite), gamma.pdf(gamma.ppf(1 - limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(gamma.ppf(limite), limite, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(gamma.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        else:
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato4.setValidator(QDoubleValidator(-999.999, 999.999, 7))
                            limite = float(self.dato4.text())
                            if limite >= gamma.ppf(0.9999) or limite <= gamma.ppf(0.0001):
                                self.alert5.setText("¡Ingrese un número dentro de la funcion!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(gamma.ppf(0.0001), limite, 100)
                                    fp2 = gamma.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, gamma.pdf(limite), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(limite, gamma.cdf(limite), 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(gamma.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, gamma.ppf(0.9999), 100)
                                    fp2 = gamma.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, gamma.pdf(limite), 'go', label='$X_{obs}$')
                                    value = gamma.cdf(limite)
                                    self.plot2.canvas.axes.plot(gamma.ppf(1 - value), 1 - value, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(1 - gamma.cdf(limite)))
        elif opcion == "Chi cuadrado":
            self.calculadora.hide()
            #Reiniciar las gráficas: 
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            #Reiniciar las alertas: 
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            #Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            #Limpiar tabla de datos: 
            self.datosC.clear()
            #Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("v: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 999.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            else:
                try:
                    v = float(self.dato1.text())
                    self.alert1.clear()
                except Exception as e:
                    self.alert1.setText("¡Ingresa un número!" + str(e))
                if v <= 0:
                    self.alert1.setText("Ingrese un número mayor que 0")
                else:
                    self.alert1.clear()
                    # Graficando Chi cuadrado
                    name = "Chi Cuadrado"
                    chiC = stats.chi2(v)
                    x = np.linspace(chiC.ppf(0.0001),
                                    chiC.ppf(0.9999), 100)
                    fmp = chiC.pdf(x) # Función de Masa de Probabilidad
                    Fp = chiC.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                              0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.02]
                    #Imprimir datos:
                    resumen = {'x': x, 'f(x) ': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = chiC.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    self.plot1.canvas.axes.plot(x, fmp)
                    #self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: f(x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    self.plot2.canvas.axes.plot(x, Fp)
                    #self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX3.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        else:                  
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato5.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
                            limite = float(self.dato5.text())
                            if limite >= 1 or limite <= 0:
                                self.alert5.setText("¡Ingrese un número entre 0 y 1!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(chiC.ppf(0.0001), chiC.ppf(limite), 100)
                                    fp2 = chiC.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(chiC.ppf(limite), chiC.pdf(chiC.ppf(limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(chiC.ppf(limite), limite, 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(chiC.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(chiC.ppf(1 - limite), chiC.ppf(0.9999), 100)
                                    x3 = np.linspace(chiC.ppf(0.0001), chiC.ppf(limite), 100)
                                    fp2 = chiC.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(chiC.ppf(1 - limite), chiC.pdf(chiC.ppf(1 - limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(chiC.ppf(limite), limite, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(chiC.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        else:
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato4.setValidator(QDoubleValidator(-999.999, 999.999, 7))
                            limite = float(self.dato4.text())
                            if limite >= chiC.ppf(0.9999) or limite <= chiC.ppf(0.0001):
                                self.alert5.setText("¡Ingrese un número dentro de la funcion!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(chiC.ppf(0.0001), limite, 100)
                                    fp2 = chiC.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, chiC.pdf(limite), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(limite, chiC.cdf(limite), 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(chiC.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, chiC.ppf(0.9999), 100)
                                    fp2 = chiC.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, chiC.pdf(limite), 'go', label='$X_{obs}$')
                                    value = chiC.cdf(limite)
                                    self.plot2.canvas.axes.plot(chiC.ppf(1 - value), 1 - value, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(1 - chiC.cdf(limite)))
        elif opcion == "t-Student":
            self.calculadora.hide()
            #Reiniciar las alertas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar las alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.show()
            self.probX2.hide()
            self.probX3.hide()
            # Limpiar pantalla de datos:
            self.datosC.clear()
            # Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("v: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 999.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            else:
                try:
                    v = float(self.dato1.text())
                    self.alert1.clear()
                except Exception as e:
                    self.alert1.setText("¡Ingresa un número!" + str(e))
                if v <= 0:
                    self.alert1.setText("Ingrese un número mayor que 0")
                else:
                    self.alert1.clear()
                    # Graficando t de student
                    name =  "t de Student"
                    t = stats.t(v)
                    x = np.linspace(t.ppf(0.00001),
                                    t.ppf(0.99999), 100)
                    fmp = t.pdf(x) # Función de Masa de Probabilidad
                    Fp = t.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                              0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = t.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    self.plot1.canvas.axes.plot(x, fmp)
                    #self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: f(x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    self.plot2.canvas.axes.plot(x, Fp)
                    #self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        else:                  
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato5.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
                            limite = float(self.dato5.text())
                            if limite >= 1 or limite <= 0:
                                self.alert5.setText("¡Ingrese un número entre 0 y 1!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(t.ppf(0.0001), t.ppf(limite), 100)
                                    fp2 = t.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(t.ppf(limite), t.pdf(t.ppf(limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(t.ppf(limite), limite, 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(t.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(t.ppf(1 - limite), t.ppf(0.9999), 100)
                                    x3 = np.linspace(t.ppf(0.0001), t.ppf(limite), 100)
                                    fp2 = t.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(t.ppf(1 - limite), t.pdf(t.ppf(1 - limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(t.ppf(limite), limite, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(t.ppf(1 - limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    x2 = np.linspace(t.ppf(0.0001), t.ppf(limite / 2), 100)
                                    x3 = np.linspace(t.ppf(1 - limite / 2), t.ppf(0.9999), 100)
                                    x4 = np.linspace(t.ppf(0.0001), t.ppf(limite), 100)
                                    fp2 = t.pdf(x2)
                                    fp3 = t.pdf(x3)
                                    self.plot1.canvas.axes.fill_betweenx(fp2, t.ppf(limite / 2), x2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.fill_betweenx(fp3, t.ppf(1 - (limite / 2)), x3, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(t.ppf(limite / 2), t.pdf(t.ppf(limite / 2)), 'go', label='$X_{obs}$')
                                    self.plot1.canvas.axes.plot(t.ppf(1 - limite / 2), t.pdf(t.ppf(1 - limite / 2)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(t.ppf(limite), limite, 'go', label='$2P(X>|x|)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(t.ppf(limite / 2)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        else:
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato4.setValidator(QDoubleValidator(-999.999, 999.999, 7))
                            limite = float(self.dato4.text())
                            if limite >= t.ppf(0.9999) or limite <= t.ppf(0.0001):
                                self.alert5.setText("¡Ingrese un número dentro de la funcion!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(t.ppf(0.0001), limite, 100)
                                    fp2 = t.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, t.pdf(limite), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(limite, t.cdf(limite), 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(t.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, t.ppf(0.9999), 100)
                                    fp2 = t.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, t.pdf(limite), 'go', label='$X_{obs}$')
                                    value = t.cdf(limite)
                                    self.plot2.canvas.axes.plot(t.ppf(1 - value), 1 - value, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(1 - t.cdf(limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    value = t.cdf(limite)
                                    if value < 0.5:
                                        x2 = np.linspace(t.ppf(0.0001), t.ppf(value), 100)
                                        x3 = np.linspace(t.ppf(1 - value), t.ppf(0.9999), 100)
                                        fp2 = t.pdf(x2)
                                        fp3 = t.pdf(x3)
                                        self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                        self.plot1.canvas.axes.fill_between(x3, fp3, facecolor='#ff007f')
                                        self.plot1.canvas.axes.plot(t.ppf(value), t.pdf(t.ppf(value)), 'go', label='$X_{obs}$')
                                        self.plot1.canvas.axes.plot(t.ppf(1 - value), t.pdf(t.ppf(1 - value)), 'go', label='$X_{obs}$')
                                        self.plot2.canvas.axes.plot(t.ppf(2*value), 2 * value, 'go', label='$P(X>x)_{calc}$')
                                        self.plot1.canvas.draw()
                                        self.plot2.canvas.draw()
                                        self.dato5.setText(str(2*value))
                                    else:
                                        x2 = np.linspace(t.ppf(0.0001), t.ppf(1 - value), 100)
                                        x3 = np.linspace(t.ppf(value), t.ppf(0.9999), 100)
                                        fp2 = t.pdf(x2)
                                        fp3 = t.pdf(x3)
                                        self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                        self.plot1.canvas.axes.fill_between(x3, fp3, facecolor='#ff007f')
                                        self.plot1.canvas.axes.plot(t.ppf(value), t.pdf(t.ppf(value)), 'go', label='$X_{obs}$')
                                        self.plot1.canvas.axes.plot(t.ppf(1 - value), t.pdf(t.ppf(1 - value)), 'go', label='$X_{obs}$')
                                        self.plot2.canvas.axes.plot(t.ppf(2 * (1 - value)),2 * (1 - value), 'go', label='$2P(X>|x|)_{calc}$')
                                        self.plot1.canvas.draw()
                                        self.plot2.canvas.draw()
                                        self.dato5.setText(str(2 * (1 - value)))
        elif opcion == "F":
            self.calculadora.hide()
            # Reiniciar las gráficas:
            self.plot1.canvas.axes.clear()
            self.plot2.canvas.axes.clear()
            # Reiniciar las alertas:
            self.alert1.clear()
            self.alert2.clear()
            self.alert3.clear()
            self.alert4.clear()
            self.alert5.clear()
            # Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            # Limpiar tabla de datos:
            self.datosC.clear()
            # Inputs:
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.show()
            self.dato5.show()
            self.info1.show()
            self.info2.show()
            self.info4.show()
            self.dato1.setValidator(QDoubleValidator(0.0000001, 999.9999999, 7))
            self.info1.setText("\u03B1: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 999.9999999, 7))
            self.info2.setText("\u03B2: ")
            self.info4.setText("x: ")
            if not self.dato1.text() and not self.dato2.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif not self.dato1.text():
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif not self.dato2.text():
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.setText("¡No ingrese comas!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
                self.alert2.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡No ingrese comas!")
                self.alert1.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                alfa = float(self.dato1.text())
                beta = float(self.dato2.text())
                if (alfa <= 0) and (beta <= 0):
                    self.alert1.setText("Ingrese un número mayor que 0")
                    self.alert2.setText("Ingrese un número mayor que 0")
                elif alfa <= 0:
                    self.alert1.setText("Ingrese un número mayor que 0")
                    self.alert2.clear()
                elif beta <= 0:
                    self.alert1.clear()
                    self.alert2.setText("Ingrese un número mayor que 0")                
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    # Graficando F
                    name = "F"
                    f = stats.f(alfa, beta)
                    x = np.linspace(f.ppf(0.0001),
                                    f.ppf(0.9999), 100)
                    fmp = f.pdf(x) # Función de Masa de Probabilidad
                    Fp = f.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                             0, 1.02]
                    #Imprimir datos:
                    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
                    resumen = pd.DataFrame(resumen)
                    self.datosC.setText(str(resumen))
                    mean, var, skew, kurt = f.stats(moments='mvsk')
                    self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                              "Varianza:\t" + str(var) + "\n" +
                                              "Asimetría:\t" + str(skew) + "\n" +
                                              "Curtosis:\t" + str(kurt)) 
                    self.plot1.canvas.axes.clear()
                    # Gráfica de la Función de Masa de Probabilidad
                    self.plot1.canvas.axes.plot(x, fmp)
                    #self.plot1.canvas.axes.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
                    self.plot1.canvas.axes.set_title('Distribución ' + name)
                    self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
                    self.plot1.canvas.axes.set_xlabel('Valores')
                    self.plot1.canvas.axes.axis(dominio)
                    self.plot1.canvas.axes.grid(True)
                    self.plot1.canvas.draw()
                    self.plot2.canvas.axes.clear()
                    # Grafíca de la Función de probabilidad acumulada
                    self.plot2.canvas.axes.plot(x, Fp)
                    #self.plot2.canvas.axes.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
                    self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
                    self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
                    self.plot2.canvas.axes.set_xlabel('Valores')
                    self.plot2.canvas.axes.axis(rango)
                    self.plot2.canvas.axes.grid(True)
                    self.plot2.canvas.draw()
                    #Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX3.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        else:                  
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato5.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
                            limite = float(self.dato5.text())
                            if limite >= 1 or limite <= 0:
                                self.alert5.setText("¡Ingrese un número entre 0 y 1!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(f.ppf(0.0001), f.ppf(limite), 100)
                                    fp2 = f.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(f.ppf(limite), f.pdf(f.ppf(limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(f.ppf(limite), limite, 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(f.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(f.ppf(1 - limite), f.ppf(0.9999), 100)
                                    x3 = np.linspace(f.ppf(0.0001), f.ppf(limite), 100)
                                    fp2 = f.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(f.ppf(1 - limite), f.pdf(f.ppf(1 - limite)), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(f.ppf(limite), limite, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato4.setText(str(f.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        else:
                            self.alert4.clear()
                            self.alert5.clear()
                            self.dato4.setValidator(QDoubleValidator(-999.999, 999.999, 7))
                            limite = float(self.dato4.text())
                            if limite >= f.ppf(0.9999) or limite <= f.ppf(0.0001):
                                self.alert5.setText("¡Ingrese un número dentro de la funcion!")
                            else:
                                if typeProbability == 'P(X<x)':
                                    x2 = np.linspace(f.ppf(0.0001), limite, 100)
                                    fp2 = f.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, f.pdf(limite), 'go', label='$X_{obs}$')
                                    self.plot2.canvas.axes.plot(limite, f.cdf(limite), 'go', label='$P(X<x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(f.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, f.ppf(0.9999), 100)
                                    fp2 = f.pdf(x2)
                                    self.plot1.canvas.axes.fill_between(x2, fp2, facecolor='#ff007f')
                                    self.plot1.canvas.axes.plot(limite, f.pdf(limite), 'go', label='$X_{obs}$')
                                    value = f.cdf(limite)
                                    self.plot2.canvas.axes.plot(f.ppf(1 - value), 1 - value, 'go', label='$P(X>x)_{calc}$')
                                    self.plot1.canvas.draw()
                                    self.plot2.canvas.draw()
                                    self.dato5.setText(str(1 - f.cdf(limite)))  


app = QApplication([])
window = MatplotlibWidget()
window.show()
app.exec_()
