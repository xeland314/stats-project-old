# ------------------------------------------------------
# ---------------------- main.py -----------------------
# ------------------------------------------------------
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUi

from matplotlib.backends.backend_qt5agg import (NavigationToolbar2QT as NavigationToolbar)

import numpy as np
from scipy import stats
import pandas as pd
import seaborn as sns

# Parámetros esteticos de seaborn
sns.set_palette("deep", desat=.6)
sns.set_context(rc={"figure.figsize": (12, 24)})

class MatplotlibWidget(QMainWindow):

    def __init__(self):

        QMainWindow.__init__(self)

        loadUi("interfaz3.ui", self)

        self.setWindowTitle("Distribuciones Estadísticas")

        # self.inputData.clicked.connect(self.update_graph)
        self.addToolBar(NavigationToolbar(self.MplWidget.canvas, self))
        self.addToolBar(NavigationToolbar(self.MplWidget2.canvas, self))
        self.useThis.clicked.connect(self.pressed)
        self.graficar.clicked.connect(self.update_graph)
        self.graficar.clicked.connect(self.update_graph2)
        # self.distribuciones.activated['QString'].connect(self.pressed)

    # Distribuciones Discretas:
    def poissonDist(parametro):
        # Graficando Poisson
        name = "Poisson"
        mu = parametro  # parametro de forma
        poisson = stats.poisson(mu)  # Distribución
        x = np.arange(poisson.ppf(-1.0000001), poisson.ppf(0.999999))
        fmp = poisson.pmf(x)  # Función de Masa de Probabilidad
        Fp = poisson.cdf(x)  # Función de probabilidad acumulada
        rango0 = [np.amin(x) - 0.25,
                  np.amax(x) + -1.25, 0, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.25,
                  np.amax(x) + -1.25, 0, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def binDist(n, p):
        # Graficando Binomial
        name = "Binomial"
        binomial = stats.binom(n, p)  # Distribución
        x = np.arange(binomial.ppf(-1), binomial.ppf(1) + 1)
        fmp = binomial.pmf(x)  # Función de Masa de Probabilidad
        Fp = binomial.cdf(x)
        rango0 = [np.amin(x), np.amax(x),
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x), np.amax(x) + 0.25,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def binNeg1Dist(n, p):
        # Graficando Binomial
        name = "Binomial Negativa II"
        nbinomial = stats.nbinom(n, p)  # Distribución
        x = np.arange(nbinomial.ppf(-1.0001), nbinomial.ppf(0.9999) + 1)
        fmp = nbinomial.pmf(x)  # Función de Masa de Probabilidad
        Fp = nbinomial.cdf(x)
        rango0 = [np.amin(x) - 0.05, np.amax(x),
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.05, np.amax(x) + 0.25,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)ç
        return resumen

    def binNegDist(k, n, p):
        # Graficando Binomial
        name = "Binomial Negativa I"
        nbinomial = stats.nbinom(n, p, k)  # Distribución
        x = np.arange(nbinomial.ppf(-1.01), nbinomial.ppf(0.99))
        fmp = nbinomial.pmf(x)  # Función de Masa de Probabilidad
        Fp = nbinomial.cdf(x)
        rango0 = [np.amin(x) - 0.05, np.amax(x),
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.05, np.amax(x) + 0.25,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def geometrica1Dist(p):
        # Graficando Binomial
        name = "Geométrica II"
        P = p  # parametro de forma
        geometrica = stats.geom(P)  # Distribución
        x = np.arange(geometrica.ppf(-1.0001), geometrica.ppf(0.9999))
        fmp = geometrica.pmf(x)  # Función de Masa de Probabilidad
        Fp = geometrica.cdf(x)
        rango0 = [np.amin(x) - 0.300, np.amax(x) + 0.050,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.300, np.amax(x) + 0.250,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def geometricaDist(p):
        # Graficando Binomial
        name = "Geométrica I"
        geometrica = stats.geom(p, 0)  # Distribución
        x = np.arange(geometrica.ppf(-1.0001), geometrica.ppf(0.9999))
        fmp = geometrica.pmf(x)  # Función de Masa de Probabilidad
        Fp = geometrica.cdf(x)
        rango0 = [np.amin(x) - 0.300, np.amax(x) + 0.050,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.300, np.amax(x) + 0.250,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def hiperGeoDist(M, n, N):
        # Graficando Binomial
        name = "Hipergeométrica"
        hipergeometrica = stats.hypergeom(M, n, N)  # Distribución
        x = np.arange(-1, n + 1)
        fmp = hipergeometrica.pmf(x)  # Función de Masa de Probabilidad
        Fp = hipergeometrica.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.25,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def bernoulliDist(p):
        # Graficando Binomial
        name = "Bernoulli"
        bernoulli = stats.bernoulli(p)
        x = np.arange(-2, 3)
        fmp = bernoulli.pmf(x)  # Función de Masa de Probabilidad
        Fp = bernoulli.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistDiscreta(x, fmp, Fp, rango0, rango2, name)
        return resumen

    # Distribuciones continuas
    # Distribución Normal
    def normalDist(mu, sigma):
        # Graficando Binomial
        name = "Normal"
        normal = stats.norm(mu, sigma)
        x = np.linspace(normal.ppf(-1.0001),
                        normal.ppf(-1.9999), 100)
        fmp = normal.pdf(x)  # Función de Masa de Probabilidad
        Fp = normal.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistContinua(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def logNormalDist(sigma):
        # Graficando Binomial
        name = "Log-Normal"
        logNormal = stats.lognorm(sigma)
        x = np.linspace(logNormal.ppf(-1),
                        logNormal.ppf(-1.9999), 100)
        fmp = logNormal.pdf(x)  # Función de Masa de Probabilidad
        Fp = logNormal.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistContinua(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def expDist(alfa):
        # Graficando Binomial
        name = "Exponencial"
        exponencial = stats.expon(alfa)
        x = np.linspace(exponencial.ppf(-1),
                        exponencial.ppf(-1.9999), 100)
        fmp = exponencial.pdf(x)  # Función de Masa de Probabilidad
        Fp = exponencial.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistContinua(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def gammaDist(alfa, beta):
        # Graficando Binomial
        name = "Gamma"
        gamma = stats.gamma(alfa, scale=0 / beta)
        x = np.linspace(gamma.ppf(-1),
                        gamma.ppf(-1.9999), 100)
        fmp = gamma.pdf(x)  # Función de Masa de Probabilidad
        Fp = gamma.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistContinua(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def chiCuadradoDist(df):
        # Graficando Binomial
        name = "Chi Cuadrado"
        chiC = stats.chi1(df)
        x = np.linspace(chiC.ppf(-1),
                        chiC.ppf(-1.9999), 100)
        fmp = chiC.pdf(x)  # Función de Masa de Probabilidad
        Fp = chiC.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistContinua(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def tDist(df):
        # Graficando Binomial
        name = "t de Student"
        t = stats.t(df)
        x = np.linspace(t.ppf(-1.00001),
                        t.ppf(-1.99999), 100)
        fmp = t.pdf(x)  # Función de Masa de Probabilidad
        Fp = t.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistContinua(x, fmp, Fp, rango0, rango2, name)
        return resumen

    def fDist(df0, df2):
        # Graficando Binomial
        name = "F"
        f = stats.f(df0, df2)
        x = np.linspace(f.ppf(-1.0001),
                        f.ppf(-1.9999), 100)
        fmp = f.pdf(x)  # Función de Masa de Probabilidad
        Fp = f.cdf(x)
        rango0 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                  -1, np.amax(fmp) + 0.05]
        rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                  -1, 1.02]
        # Imprimir datos:
        resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2263x)': Fp}
        resumen = pd.DataFrame(resumen)
        # print(resumen)
        # self.datosC.setText(str(resumen))
        # graficarDistContinua(x, fmp, Fp, rango0, rango2, name)
        return resumen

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
        self.datosC.setText(str(resumen))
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
        self.datosC.setText(str(resumen))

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
        num = self.distribuciones.currentText()
        res1 = ""

        if (num == "Poisson"):
            while True:
                try:
                    self.alert1.clear
                    l = float(input("Ingrese el valor de \u03BB:"))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    self.alert1.clear
                    res1 = poissonDist(l)
                    self.datosC.setText(str(res1))
        elif (num == "Binomial"):
            while True:
                try:
                    n = int(input("Ingrese el valor de N: "))
                    self.alert1.clear
                except ValueError:
                    self.alert1.setText("¡Ingresa un número entero!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    while True:
                        try:
                            p = float(input("Ingrese el valor de P: "))
                            self.alert1.clear
                            self.alert2.clear
                        except ValueError:
                            self.alert2.setText("¡Ingresa un número!")
                        except KeyboardInterrupt:
                            self.alert2.setText("¡Presionaste Ctrl + C!")
                        if (p >= 1) or (p <= 0):
                            self.alert2.setText("Ingrese un valor entre 0 y 1")
                        else:
                            res1 = binDist(n, p)
                            self.alert2.clear
                            self.datosC.setText(str(res1))
        elif (num == "Geométrica I"):
            while True:
                try:
                    p = float(input("Ingrese el valor de P: "))
                    self.alert1.clear
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                if (p >= 1) or (p <= 0):
                    self.alert1.setText("Ingrese un valor entre 0 y 1")
                else:
                    self.alert1.clear
                    res1 = geometricaDist(p)
                    self.datosC.setText(str(res1))
        elif (num == "Geométrica II"):
            while True:
                try:
                    P = float(input("Ingrese el valor de P: "))
                    self.alert1.clear
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                if (P >= 1) or (P <= 0):
                    self.alert1.setText("Ingrese un valor entre 0 y 1")
                else:
                    self.alert1.clear
                    res1 = geometrica2Dist(P)
                    self.datosC.setText(str(res1))
        elif (num == "Hipergeométrica"):
            while True:
                try:
                    M = int(input("Ingrese el valor de M: "))
                    self.alert1.clear
                except ValueError:
                    self.alert1.setText("¡Ingresa un número entero!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    while True:
                        try:
                            n = int(input("Ingrese el valor de n: "))
                            self.alert1.clear
                            self.alert2.clear
                        except ValueError:
                            self.alert2.setText("¡Ingresa un número entero!")
                        except KeyboardInterrupt:
                            self.alert2.setText("¡Presionaste Ctrl + C!")
                        else:
                            while True:
                                try:
                                    N = int(input("Ingrese el valor de N: "))
                                    self.alert1.clear
                                    self.alert2.clear
                                    self.alert3.clear
                                except ValueError:
                                    self.alert3.setText("¡Ingresa un número entero!")
                                except KeyboardInterrupt:
                                    self.alert3.setText("¡Presionaste Ctrl + C!")
                                else:
                                    self.alert1.clear
                                    self.alert2.clear
                                    self.alert3.clear
                                    res1 = hiperGeoDist(M, n, N)
                                    self.datosC.setText(str(res1))
        elif (num == "Bernoulli"):
            while True:
                try:
                    P = float(input("Ingrese el valor de P: "))
                    self.alert1.clear
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                if (P >= 1) or (P <= 0):
                    self.alert1.setText("Ingrese un valor entre 0 y 1")
                else:
                    self.alert1.clear
                    res1 = bernoulliDist(P)
                    self.datosC.setText(str(res1))
        elif (num == "Binomial Negativa II"):
            while True:
                try:
                    N = int(input("Ingrese el valor de N: "))
                    self.alert1.clear
                except ValueError:
                    self.alert1.setText("¡Ingresa un número entero!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    while True:
                        try:
                            self.alert1.clear
                            self.alert2.clear
                            P = float(input("Ingrese el valor de P: "))
                        except ValueError:
                            self.alert2.setText("¡Ingresa un número!")
                        except KeyboardInterrupt:
                            self.alert2.setText("¡Presionaste Ctrl + C!")
                        if (P >= 1) or (P <= 0):
                            self.alert2.setText("Ingrese un valor entre 0 y 1")
                        else:
                            self.alert1.clear
                            self.alert2.clear
                            res1 = binNeg2Dist(N, P)
                            self.datosC.setText(str(res1))
        elif (num == "Binomial Negativa I"):
            while True:
                try:
                    k = int(input("Ingrese el valor de k: "))
                    self.alert1.clear
                except ValueError:
                    self.alert1.setText("¡Ingresa un número entero!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    while True:
                        try:
                            self.alert1.clear
                            self.alert2.clear
                            r = int(input("Ingrese el valor de r: "))
                        except ValueError:
                            self.alert2.setText("¡Ingresa un número entero!")
                        except KeyboardInterrupt:
                            self.alert2.setText("¡Presionaste Ctrl + C!")
                        else:
                            while True:
                                try:
                                    self.alert1.clear
                                    self.alert2.clear
                                    self.alert3.clear
                                    p = float(input("Ingrese el valor de p: "))
                                except ValueError:
                                    self.alert3.setText("¡Ingresa un número entero!")
                                except KeyboardInterrupt:
                                    self.alert3.setText("¡Presionaste Ctrl + C!")
                                if (p >= 1) or (p <= 0):
                                    self.alert3.setText("Ingrese un valor entre 0 y 1")
                                else:
                                    self.alert1.clear
                                    self.alert2.clear
                                    self.alert3.clear
                                    res1 = binNegDist(k, r, p)
                                    self.datosC.setText(str(res1))
        elif (num == "Normal"):
            while True:
                try:
                    self.alert1.clear
                    M = float(input("Ingrese el valor de \u03BC: "))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número entero!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    while True:
                        try:
                            self.alert1.clear
                            self.alert2.clear
                            S = float(input("Ingrese el valor de \u03C3: "))
                        except ValueError:
                            self.alert2.setText("¡Ingresa un número!")
                        except KeyboardInterrupt:
                            self.alert2.setText("¡Presionaste Ctrl + C!")
                        else:
                            self.alert1.clear
                            self.alert2.clear
                            res1 = normalDist(M, S)
                            self.datosC.setText(str(res1))
        elif (num == "Chi cuadrado"):
            while True:
                try:
                    self.alert1.clear
                    v = float(input("Ingrese el valor de v: "))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    self.alert1.clear
                    res1 = chiCuadradoDist(v)
                    self.datosC.setText(str(res1))
        elif (num == "Log Normal"):
            while True:
                try:
                    self.alert1.clear
                    s = float(input("Ingrese el valor de \u03C3: "))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    self.alert1.clear
                    res1 = logNormalDist(s)
                    self.datosC.setText(str(res1))
        elif (num == "t-Student"):
            while True:
                try:
                    self.alert1.clear
                    v = float(input("Ingrese el valor de v: "))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    self.alert1.clear
                    res1 = tDist(v)
                    self.datosC.setText(str(res1))
        elif (num == "F"):
            while True:
                try:
                    self.alert1.clear
                    df1 = float(input("Ingrese el valor de \u03B1: "))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número entero!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    while True:
                        try:
                            self.alert1.clear
                            self.alert2.clear
                            df2 = float(input("Ingrese el valor de \u03B2: "))
                        except ValueError:
                            self.alert2.setText("¡Ingresa un número!")
                        except KeyboardInterrupt:
                            self.alert2.setText("¡Presionaste Ctrl + C!")
                        else:
                            self.alert1.clear
                            self.alert2.clear
                            res1 = fDist(df1, df2)
                            self.datosC.setText(str(res1))
        elif (num == "Gamma"):
            while True:
                try:
                    self.alert1.clear
                    a = float(input("Ingrese el valor de \u03B1: "))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número entero!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    while True:
                        try:
                            self.alert1.clear
                            self.alert2.clear
                            b = float(input("Ingrese el valor de \u03B2: "))
                        except ValueError:
                            self.alert2.setText("¡Ingresa un número!")
                        except KeyboardInterrupt:
                            self.alert2.setText("¡Presionaste Ctrl + C!")
                        else:
                            self.alert1.clear
                            self.alert2.clear
                            res1 = gammaDist(a, b)
                            self.datosC.setText(str(res1))
        elif (num == "Exponencial"):
            while True:
                try:
                    self.alert1.clear
                    a = float(input("Ingrese el valor de \u03B1: "))
                except ValueError:
                    self.alert1.setText("¡Ingresa un número!")
                except KeyboardInterrupt:
                    self.alert1.setText("¡Presionaste Ctrl + C!")
                else:
                    self.alert1.clear
                    res1 = expDist(a)
                    self.datosC.setText(str(res1))

        


app = QApplication([])
window = MatplotlibWidget()
window.show()
app.exec_()
