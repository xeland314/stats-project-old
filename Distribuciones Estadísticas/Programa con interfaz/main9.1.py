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

        loadUi("interfaz6.ui", self)

        self.setWindowTitle("Distribuciones Estadísticas")

        self.addToolBar(NavigationToolbar(self.plot1.canvas, self))
        self.addToolBar(NavigationToolbar(self.plot2.canvas, self))
        #self.calcular.clicked.connect(self.menuDist)
        #self.graficar.clicked.connect(self.menuDist)
        self.graficar.clicked.connect(self.informacion)
        #self.distribuciones.currentTextChanged.connect(self.menuDist)
        self.distribuciones.currentTextChanged.connect(self.informacion)
        #self.funcion.currentTextChanged.connect(self.menuDist)
        #self.probX.currentTextChanged.connect(self.menuDist)
        #self.probX2.currentTextChanged.connect(self.menuDist)
        #self.probX3.currentTextChanged.connect(self.menuDist)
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

    def countPoints(self, number):
        ans = False
        count = 0 
        for i in range(0, len(number), 1):
            if number[i] == '.':
                count = count + 1
            else:
                count = count + 0
        if count >= 2:
            ans = True
        else:
            ans = False
        return ans

    def informacion(self):
        opcion = self.distribuciones.currentText()
        if opcion == "Ninguna":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Bernoulli":
            # ------------ Información de la función --------------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Distribución de Bernoulli')
            texto = ("Si en un experimento aleatorio, los resultados son dos únicas opciones: "
                     "éxito o fracaso; se dice que el experimento es un proceso Bernoulli.\n")
            texto1 = ("p: probabilidad de éxito\n"
                      "q: probabilidad de fracaso\n")
            texto2 = "donde, $1=p+q$"
            texto3 = r"$X=0 \vee X=1$"
            texto4 = "Función de probabilidad de X:"
            eq0 = r'$P(X=0)=1-p=q$'
            eq1 = r'$P(X=1)=p$'
            texto5 = r"Si $k\neq0$ y $k\neq1$, entonces"
            eq2 = r'$P(X=k)=0$'
            # ------------------- Posiciones ---------------------
            self.informacion1.canvas.axes.text(-0.13, 8.5, texto , ha='left', va='center', size=10, wrap=True)
            self.informacion1.canvas.axes.text(0.5, 6.6, texto1 , ha='center', va='center', size=10, wrap=False)
            self.informacion1.canvas.axes.text(-0.13, 5.6, texto2 + '\n', ha='left', va='center', size=10, wrap=True)
            self.informacion1.canvas.axes.text(0.5, 5.0, texto3 , ha='center', va='center', size=10, wrap=True)
            self.informacion1.canvas.axes.text(-0.13, 4.25, texto4 , ha='left', va='center', size=10, wrap=True)
            self.informacion1.canvas.axes.text(0.5, 3.4, eq0 + '\n' + eq1, ha='center', va='center', size=10, wrap=True)
            self.informacion1.canvas.axes.text(-0.13, 2.6, texto5 , ha='left', va='center', size=10, wrap=True)
            self.informacion1.canvas.axes.text(0.5, 2.1, eq2 , ha='center', va='center', size=10, wrap=True)
            # ----------------- Configuración -------------------
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # -------------- Fórmulas, ecuaciones ---------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Momentos')
            eq3 = r"$E(X)=\mu=p$"
            eq4 = r"$V(X)=pq=p(1-p)$"
            eq5 = r"$\frac{1-2p}{\sqrt{pq}}$"
            eq6 = r"$\frac{1-6pq}{pq}$"
            # ------------------ Posiciones ---------------------
            self.informacion2.canvas.axes.text(-0.13, 9.25, "Esperanza o media:\n", ha='left', va='center', size=10, wrap=True)
            self.informacion2.canvas.axes.text(0.5, 8.6, eq3 + '\n', ha='center', va='center', size=10, wrap=True)
            self.informacion2.canvas.axes.text(-0.13, 8, "Varianza:\n", ha='left', va='center', size=10, wrap=True)
            self.informacion2.canvas.axes.text(0.5, 7.6, eq4, ha='center', va='center', size=10, wrap=True)
            self.informacion2.canvas.axes.text(-0.13, 6.7, "Asimetría:\n" , ha='left', va='center', size=10, wrap=True)
            self.informacion2.canvas.axes.text(0.5, 6.15, eq5, ha='center', va='center', size=14, wrap=True)
            self.informacion2.canvas.axes.text(-0.13, 5.1, "Curtosis:\n" , ha='left', va='center', size=10, wrap=True)
            self.informacion2.canvas.axes.text(0.5, 4.4, eq6, ha='center', va='center', size=14, wrap=True)
            # ---------------- Configuración --------------------
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Binomial":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Distribución Binomial')
            text0 = ("Una variable aleatoria binomial se puede "
                     "describir como la suma de n procesos de Bernoulli (X) "
                     "independientes entre sí; todos con igual probabilidad de éxito p.")
            eq0 = r"$Y=\sum_{i=0}^{n}X_{i}$"
            text1 = "Y: Número de éxitos en n intentos"
            text2 = r"Se simboliza: $X\backsim$B(n,p)"
            text3 = "Función de masa de probabilidad:"
            eq1 = r"$p(x)=P(X=x)=\binom{n}{x}p^{x}(1-p)^{n-x}$"
            text4 = "donde\n"
            text5 = (r"$n\geqslant1$\n"
                     r"$0\leqslantp\leqslant1$\n"
                     r"$x\geqslant0$\n")
            # ------------------- Posiciones ---------------------
            self.informacion1.canvas.axes.text(-0.13, 8.6, text0, ha='left', va='center', size=9, wrap=True)
            self.informacion1.canvas.axes.text(0.5, 6.9, eq0, ha='center', va='center', size=10, wrap=False)
            self.informacion1.canvas.axes.text(0.5, 6, text1, ha='center', va='center', size=9, wrap=False)
            #self.informacion1.canvas.axes.text(0.5, 5.5, text2, ha='center', va='center', size=9, wrap=True)
            self.informacion1.canvas.axes.text(-0.13, 4.75, text3, ha='left', va='center', size=10, wrap=True)
            self.informacion1.canvas.axes.text(0.5, 3.85, eq1, ha='center', va='center', size=10, wrap=False)
            #self.informacion1.canvas.axes.text(, ha='left', va='center', size=10, wrap=True)
            #self.informacion1.canvas.axes.text(, ha='center', va='center', size=10, wrap=True)

            # ---------------- Configuración ------------------
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            # ---------------- Configuración ------------------
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Geométrica I":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Geométrica II":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Binomial Negativa I":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Binomial Negativa II":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Hipergeométrica":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Poisson":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Normal":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Log Normal":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "t-Student":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Exponencial":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Gamma":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "Chi cuadrado":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()
        elif opcion == "F":
            # ---------- Información de la función -----------
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.set_title('Seleccione una distribución')
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
            # ------------ Fórmulas, ecuaciones --------------
            self.informacion2.canvas.axes.clear()
            self.informacion2.canvas.axes.set_title('Seleccione una distribución')
            self.informacion2.canvas.axes.axis([0, 1, 0, 10])
            self.informacion2.canvas.axes.set_axis_off()
            self.informacion2.canvas.draw()        
        else:
            self.informacion1.canvas.axes.clear()
            self.informacion1.canvas.axes.plot(0, 0)
            self.informacion1.canvas.axes.text(0.5, 0.5, 'Hola3', ha='center', va='center', size=10)
            self.informacion1.canvas.axes.axis([0, 1, 0, 10])
            self.informacion1.canvas.axes.set_axis_off()
            self.informacion1.canvas.draw()
        

    def plotProbContinueFunction(self, domain, rang1, rang2, axis1, axis2, name):
        # Gráfica de la Función de Masa de Probabilidad
        self.plot1.canvas.axes.clear()
        self.plot1.canvas.axes.plot(domain, rang1)
        self.plot1.canvas.axes.set_title('Distribución ' + name)
        self.plot1.canvas.axes.set_ylabel('p(x)')
        self.plot1.canvas.axes.set_xlabel('x')
        self.plot1.canvas.axes.axis(axis1)
        self.plot1.canvas.axes.grid(True)
        self.plot1.canvas.draw()
        # Grafíca de la Función de probabilidad acumulada
        self.plot2.canvas.axes.clear()
        self.plot2.canvas.axes.plot(domain, rang2)
        self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
        self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
        self.plot2.canvas.axes.set_xlabel('x')
        self.plot2.canvas.axes.axis(axis2)
        self.plot2.canvas.axes.grid(True)
        self.plot2.canvas.draw()
        return True

    def plotProbDiscreteFunction(self, domain, rang1, rang2, axis1, axis2, name):
        # Gráfica de la Función de Masa de Probabilidad
        self.plot1.canvas.axes.clear()
        self.plot1.canvas.axes.vlines(domain, 0, rang1, colors='r', lw=5, alpha=0.5)
        self.plot1.canvas.axes.set_title('Distribución ' + name)
        self.plot1.canvas.axes.set_ylabel('Probabilidad: F(X = x)')
        self.plot1.canvas.axes.set_xlabel('x')
        self.plot1.canvas.axes.axis(axis1)
        self.plot1.canvas.axes.grid(True)
        self.plot1.canvas.draw()
        # Grafíca de la Función de probabilidad acumulada
        self.plot2.canvas.axes.clear()
        self.plot2.canvas.axes.vlines(domain, 0, rang2, colors='b', lw=5, alpha=0.5)
        self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
        self.plot2.canvas.axes.set_ylabel('F(X \u2264 x)')
        self.plot2.canvas.axes.set_xlabel('x')
        self.plot2.canvas.axes.axis(axis2)
        self.plot2.canvas.axes.grid(True)
        self.plot2.canvas.draw()
        return True

    def plotRegion(self, domain, rang, point1, point2, legend):
        self.plot1.canvas.axes.fill_between(domain, rang, facecolor='#ff007f')
        self.plot1.canvas.axes.plot(point1[0], point1[1], 'go', label='$X_{obs}$')
        self.plot2.canvas.axes.plot(point2[0], point2[1], 'go', label=str(legend) + '_{calc}$')
        self.plot1.canvas.draw()
        self.plot2.canvas.draw()
        return True
    
    def printMoments(self, mean, var, skew, kurt):
        self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                  "Varianza:\t" + str(var) + "\n" +
                                  "Asimetría:\t" + str(skew) + "\n" +
                                  "Curtosis:\t" + str(kurt))
        return True

    def printTable(self, domain, rang1, rang2):
        #Imprimir datos:
        summary = {'X': domain, 'P(X=x)': rang1, 'P(X\u2264x)': rang2}
        summary = pd.DataFrame(summary)
        self.datosC.setText(str(summary))
        return True
        


app = QApplication([])
window = MatplotlibWidget()
window.show()
app.exec_()
