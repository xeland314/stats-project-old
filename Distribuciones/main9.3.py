# ------------------------------------------------------
# ---------------------- main.py -----------------------
# ------------------------------------------------------

from PyQt5.QtWidgets import *
from PyQt5.uic import loadUi
from PyQt5.QtCore import *
from PyQt5.QtGui import QIntValidator, QDoubleValidator
from matplotlib.backends.backend_qt5agg import (NavigationToolbar2QT as NavigationToolbar)
import numpy as np
from scipy import stats
import seaborn as sns
import matplotlib
matplotlib.use('Qt5Agg')

import xlwt
from xlwt import *

# --------- Parámetros esteticos de seaborn ------------
sns.set_palette("deep", desat=.5)
sns.set_context(rc={"figure.figsize": (3, 9)})
# ------------------------------------------------------

class MatplotlibWidget(QMainWindow):

    def __init__(self):

        QMainWindow.__init__(self)

        loadUi("interfaz8.ui", self)

        self.setWindowTitle("Distribuciones Estadísticas")

        self.addToolBar(NavigationToolbar(self.plot1.canvas, self))
        self.addToolBar(NavigationToolbar(self.plot2.canvas, self))
        self.distribuciones.currentTextChanged.connect(self.clearData)
        self.calcular.clicked.connect(self.menuDist)
        self.graficar.clicked.connect(self.menuDist)
        self.exportData.clicked.connect(self.saveTable)
        self.distribuciones.currentTextChanged.connect(self.menuDist)
        self.distribuciones.currentTextChanged.connect(self.information)
        self.funcion.currentTextChanged.connect(self.menuDist)
        self.probX.currentTextChanged.connect(self.menuDist)
        self.probX2.currentTextChanged.connect(self.menuDist)
        self.probX3.currentTextChanged.connect(self.menuDist)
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

    def catchPoint(self, number):
        ans = False
        for i in range(0, len(number), 1):
            if number[i] == '.':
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

    def clearData(self):
        self.calculadora.hide()
        # Reiniciar gráficas: 
        self.plot1.canvas.axes.clear()
        self.plot2.canvas.axes.clear()
        self.plot1.canvas.draw()
        self.plot2.canvas.draw()
        # Reiniciar alertas:
        self.alert1.clear()
        self.alert2.clear()
        self.alert3.clear()
        self.alert4.clear()
        self.alert5.clear()
        # Vaciar los inputs:
        self.dato1.clear()
        self.dato2.clear()
        self.dato3.clear()
        self.dato4.clear()
        self.dato5.clear()
        # Limpiar tabla :
        self.dataTable.clearContents()
        self.dataTable.setRowCount(0)

    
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
        self.plot2.canvas.axes.axhline(1, color='r', linestyle='--')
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
        self.plot1.canvas.axes.vlines(domain, 0, rang1, colors='#2397d5', linestyle='--', lw=2, alpha=0.5)
        for i in range(0, len(domain) - 1,1):
            self.plot1.canvas.axes.hlines(0, domain[i] + 0.025, domain[i+1] - 0.025, colors='b',lw=2, alpha=0.5)
        self.plot1.canvas.axes.hlines(0, np.amin(domain) - 100, np.amin(domain), color='b', linestyle='-', lw=2, alpha=0.5)
        self.plot1.canvas.axes.hlines(0, np.amax(domain), np.amax(domain) + 100, color='b', linestyle='-', lw=2, alpha=0.5)
        self.plot1.canvas.axes.plot(domain, rang1, 'bo')
        self.plot1.canvas.axes.set_title('Distribución ' + name)
        self.plot1.canvas.axes.set_ylabel('P(X = x)')
        self.plot1.canvas.axes.set_xlabel('x')
        self.plot1.canvas.axes.axis(axis1)
        self.plot1.canvas.axes.grid(True)
        self.plot1.canvas.draw()
        # Grafíca de la Función de probabilidad acumulada
        self.plot2.canvas.axes.clear()
        self.plot2.canvas.axes.vlines(domain, 0, rang2, colors='#2397d5', linestyle='--',lw=2, alpha=0.5)
        for i in range(0, len(domain) - 1,1):
            self.plot2.canvas.axes.hlines(rang2[i], domain[i], domain[i+1], colors='b',lw=2, alpha=0.5)
        self.plot2.canvas.axes.hlines(0, np.amin(domain) - 100, np.amin(domain), color='b', linestyle='-', lw=2, alpha=0.5)
        self.plot2.canvas.axes.hlines(1, np.amax(domain), np.amax(domain) + 100, color='b', linestyle='-', lw=2, alpha=0.5)
        self.plot2.canvas.axes.plot(domain, rang2, 'bo')
        self.plot2.canvas.axes.set_title('Distribución ' + name + ' Acumulada')
        self.plot2.canvas.axes.set_ylabel('P(X \u2264 x)')
        self.plot2.canvas.axes.set_xlabel('x')
        self.plot2.canvas.axes.axis(axis2)
        self.plot2.canvas.axes.grid(True)
        self.plot2.canvas.draw()
        return True

    def plotRegion(self, domain, rang, point1, point2, legend):
        self.plot1.canvas.axes.fill_between(domain, rang, facecolor='#2397d5')
        self.plot1.canvas.axes.plot(point1[0], point1[1], 'go', label='$X_{obs}$')
        self.plot2.canvas.axes.plot(point2[0], point2[1], 'go', label=str(legend) + '$_{calc}$')
        self.plot2.canvas.axes.axhline(point2[1], color='green', linestyle='--', lw=2, alpha=0.5)
        self.plot1.canvas.draw()
        self.plot2.canvas.draw()
        return True

    def plotRegionDiscrete(self, domain1, rang1, domain2, rang2, prob):
        self.plot1.canvas.axes.vlines(domain1, 0, rang1, colors='#d81c44', linestyle='--',lw=2, alpha=0.5)
        self.plot1.canvas.axes.plot(domain1, rang1, 'ro')
        self.plot2.canvas.axes.axhline(prob, color='#d81c44', linestyle='--', lw=2, alpha=0.5)
        self.plot2.canvas.axes.hlines(0, np.amin(domain2) - 100, np.amin(domain2), color='b', linestyle='-', lw=2, alpha=0.5)
        self.plot2.canvas.axes.vlines(domain2, 0, rang2, colors='#d81c44', linestyle='--',lw=2, alpha=0.5)
        self.plot2.canvas.axes.plot(domain2, rang2, 'ro')
        if len(domain2) > 1:
            for i in range(0, len(domain2) - 1,1):
                self.plot2.canvas.axes.hlines(rang2[i], domain2[i], domain2[i+1], colors='#f00732',lw=2, alpha=0.5)
                self.plot1.canvas.draw()
                self.plot2.canvas.draw()
        else:
            self.plot1.canvas.draw()
            self.plot2.canvas.draw()
        return True
    
    def plotRegionDiscrete1(self, domain1, rang1, prob):
        self.plot1.canvas.axes.vlines(domain1, 0, rang1, colors='#d81c44', linestyle='--',lw=2, alpha=0.5)
        self.plot1.canvas.axes.plot(domain1, rang1, 'ro')
        self.plot2.canvas.axes.axhline(prob, color='#d81c44', linestyle='--', lw=2, alpha=0.5)
        self.plot1.canvas.draw()
        self.plot2.canvas.draw()
        return True
    
    def printMoments(self, mean, var, skew, kurt):
        self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                  "Varianza:\t" + str(var) + "\n" +
                                  "Asimetría:\t" + str(skew) + "\n" +
                                  "Curtosis:\t" + str(kurt + 3))
        return True

    def printTable(self, domain, rang1, rang2):
        # QTable:
        self.dataTable.setRowCount(len(domain))
        for i in range(0, len(domain),1):
            for j in range(0, 3, 1):
                if j == 0:
                    self.dataTable.setItem(i, j, QTableWidgetItem(str(round(domain[i], 6))))
                elif j == 1:
                    self.dataTable.setItem(i, j, QTableWidgetItem(str(round(rang1[i], 6))))
                elif j == 2:
                    self.dataTable.setItem(i, j, QTableWidgetItem(str(round(rang2[i], 6))))
        return True

    def saveTable(self):
        if self.dataTable.rowCount() == 0:
            self.msgBox = QMessageBox()
            self.msgBox.setWindowTitle("Advertencia")
            self.msgBox.setText("¡Tabla vacía!           ")
            self.msgBox.setStandardButtons(QMessageBox.Ok)
            self.msgBox.exec()
        else:
            filename,_ = QFileDialog.getSaveFileName(self, 'Guardar archivo', '', ".xls(*.xls)")
            try:
                wbk = xlwt.Workbook()
                sheet = wbk.add_sheet("sheet", cell_overwrite_ok=True)
                style = xlwt.XFStyle()
                font = xlwt.Font()
                font.bold = True
                style.font = font
                model = self.dataTable.model()
                for c in range(model.columnCount()):
                    text = model.headerData(c, Qt.Horizontal)
                    sheet.write(0, c+1, text, style=style)

                for r in range(model.rowCount()):
                    text = model.headerData(r, Qt.Vertical)
                    sheet.write(r+1, 0, text, style=style)

                for c in range(model.columnCount()):
                    for r in range(model.rowCount()):
                        text = model.data(model.index(r, c))
                        text = text.replace('.',',')
                        sheet.write(r+1, c+1, text)
                wbk.save(filename)
            except Exception:
                app.exec_()

    def information(self):
        option2 = self.distribuciones.currentText()
        if option2 == "Ninguna":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ----- Resumen -----
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # ----- Momentos ----
            self.infoFunction.clear()
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            # ----- Media -----
            self.mean1.canvas.axes.clear()
            self.mean1.canvas.axes.text(0.5, 0.5, '. . .',
                                        ha='center', va='center',
                                        size=30, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ---- Varianza ---
            self.var1.canvas.axes.clear()
            self.var1.canvas.axes.text(0.5, 0.5, '. . .',
                                       ha='center', va='center'
                                       , size=30, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # --- Asimetría ---
            self.skew1.canvas.axes.clear()
            self.skew1.canvas.axes.text(0.5, 0.5, '. . .',
                                        ha='center', va='center',
                                        size=30, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ---- Curtosis ---
            self.kurt1.canvas.axes.clear()
            self.kurt1.canvas.axes.text(0.5, 0.5, '. . .',
                                        ha='center', va='center',
                                        size=30, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Bernoulli":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Si en un experimento aleatorio, los resultados son dos únicas opciones: "
                     "éxito o fracaso; se dice que el experimento es un proceso Bernoulli.\n")
            texto1 = ("\np: probabilidad de éxito\n"
                      "q: probabilidad de fracaso\n")
            texto2 = "\ndonde, 1 = p + q"
            texto3 = "Función de probabilidad de X:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.15, 1, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.875, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.15, 0.8, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.15, 0.65, texto3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r'$P(X=0)=1-p=q$'
            eq1 = r'$P(X=1)=p$'
            eq2 = r"Si $k\neq0$ y $k\neq1$, entonces,"
            eq3 = r'$P(X=k)=0$'
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.6, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.55, eq1,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.475, eq2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.425, eq3,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$p$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=10, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$pq \quad = \quad p(1-p)$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=10, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{1-2p}{\sqrt{pq}} \quad = \quad \frac{1-2p}{\sqrt{p(p-1)}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$\frac{1-6p(1-p)}{p(1-p)}+3$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Binomial":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Una variable aleatoria binomial se puede "
                    "describir como la suma de n procesos de Bernoulli (X) "
                    "independientes entre sí; todos con igual probabilidad de éxito p.")
            texto1 = "\n\nX: «Número de éxitos en n intentos»"
            texto2 = "Función de probabilidad de X:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.7, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.75, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$X=\sum_{i=0}^{n}X_{i}$"
            eq1 = r"$X \quad \backsim \quad B(n,p)$"
            eq2 = r"$\mathrm{p(x)=P(X=x)=\binom{n}{x}p^{x}(1-p)^{n-x}}$"
            tx3 = "donde:"
            eq4 = r"$n\;≥\;1$"
            eq5 = r"$0\;≤\;p\;≤\;1$"
            eq6 = r"$0\;≤\;x\;≤\;n$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.84, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.585, eq1,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.5, eq2,
                                              ha='center', va='center',
                                              size=11, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.4, tx3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.15, 0.35, eq4,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.15, 0.3, eq5,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.15, 0.25, eq6,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq7 = r"$np$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq7,
                                        ha='center', va='center',
                                        size=11, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq8 = r"$npq \quad = \quad np(1-p)$"
            self.var1.canvas.axes.text(0.5, 0.5, eq8,
                                       ha='center', va='center',
                                       size=11, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq9 = r"$\frac{1-2p}{\sqrt{npq}}\quad = \quad \frac{1-2p}{\sqrt{np(1-p)}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq9,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq10 = r"$\mathtt{\frac{1-6p(1-p)}{np(1-p)}+3}$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq10,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Geométrica I":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Un experimento aleatorio definido por una secuencia "
                     "de procesos de Bernoulli, independientes, con probabilidad "
                     "de éxito constante e igual a p, se define la "
                     "variable aleatoria discreta X como:")
            texto1 = "X: «Número de intentos antes de obtener el primer éxito»"
            texto2 = "Función de probabilidad de X:"
            texto3 = "Función de probabilidad acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.01, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.83, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.69, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.37, texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$X \quad \backsim \quad \mathit{G}(p) \quad (\mathtt{I})$"
            eq1 = r"$\mathrm{p(x)=P(X=x)=p(1-p)^{x}}$"
            tx2 = "donde:"
            eq2 = r"$x\;≥\;0$"
            eq3 = r"$0\;≤\;p\;≤\;1$"
            eq4 = r"$\mathrm{F(x)=1-(1-p)^{\lfloor x \rfloor}}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.75, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.62, eq1,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.55, tx2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.5, eq2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.45, eq3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.295, eq4,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\frac{q}{p} \quad = \quad \frac{1-p}{p}$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{q}{p^{2}} \quad = \quad \frac{1-p}{p^{2}}$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{2-p}{\sqrt{1-p}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$3+\frac{p^{2}-6p+6}{1-p}$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Geométrica II":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Un experimento aleatorio definido por una secuencia "
                     "de procesos de Bernoulli, independientes, con probabilidad "
                     "de éxito constante e igual a p, se define la "
                     "variable aleatoria discreta X como:")
            texto1 = "X: «Intento dónde ocurre el primer éxito»"
            texto2 = "Función de probabilidad de X:"
            texto3 = "Función de probabilidad acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.01, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.83, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.69, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.365, texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$X \quad \backsim \quad \mathit{G}(p) \quad (\mathtt{II})$"
            eq1 = r"$\mathrm{p(x)=P(X=x)=p(1-p)^{x-1}}$"
            tx2 = "donde:"
            eq2 = r"$x\;≥\;0$"
            eq3 = r"$0\;≤\;p\;≤\;1$"
            eq4 = r"$\mathrm{F(x)=1-(1-p)^{\lfloor x \rfloor}}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.75, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.62, eq1,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.55, tx2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.5, eq2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.45, eq3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.295, eq4,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\frac{1}{p}$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{q}{p^{2}}=\frac{1-p}{p^{2}}$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{2-p}{\sqrt{1-p}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$3+\frac{p^{2}-6p+6}{1-p}$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Binomial Negativa I":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Un experimento aleatorio definido por una secuencia "
                     "de procesos de Bernoulli, independientes, con probabilidad "
                     "de éxito constante e igual a p, se define la "
                     "variable aleatoria discreta X como:")
            texto1 = "X: «Número de intentos hasta obtener k éxitos»"
            texto2 = "Función de probabilidad de X:"
            texto3 = "Función de probabilidad acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.01, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.83, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.69, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.34, texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$X \quad \backsim \quad \mathit{BN}(k, p) \quad (\mathtt{I})$"
            eq1 = r"$\mathrm{p(x)=P(X=x)=\binom{x+k-1}{k-1}p^{k}(1-p)^{x}}$"
            tx2 = "donde:"
            eq2 = r"$k\;≥\;1$"
            eq3 = r"$x\;≥\;0$"
            eq4 = r"$0\;≤\;p\;≤\;1$"
            eq5 = r"$\mathrm{F(x)=\sum_{i=0}^{\lfloor x \rfloor}\binom{i+k-1}{i}p^{k}(1-p)^{i}}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.75, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.62, eq1,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.55, tx2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.5, eq2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.45, eq3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.4, eq4,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.26, eq5,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\frac{kq}{p}=\frac{k(1-p)}{p}$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{kq}{p^{2}}=\frac{k(1-p)}{p^{2}}$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{2-p}{\sqrt{k(1-p)}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$3+\frac{p^{2}-6p+6}{k(1-p)}$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Binomial Negativa II":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Un experimento aleatorio definido por una secuencia "
                     "de procesos de Bernoulli, independientes, con probabilidad "
                     "de éxito constante e igual a p, se define la "
                     "variable aleatoria discreta X como:")
            texto1 = "X: «El intento donde ocurre el k-ésimo éxito»"
            texto2 = "Función de probabilidad de X:"
            texto3 = "Función de probabilidad acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.01, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.83, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.69, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.33, texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$X \quad \backsim \quad \mathit{BN}(k, p) \quad (\mathtt{II})$"
            eq1 = r"$\mathrm{p(x)=P(X=x)=\binom{x-1}{k-1}p^{k}(1-p)^{x-k}}$"
            tx2 = "donde:"
            eq2 = r"$k\;≥\;1$"
            eq3 = r"$x\;≥\;k$"
            eq4 = r"$0\;≤\;p\;≤\;1$"
            eq5 = r"$\mathrm{F(x)=\sum_{i=0}^{\lfloor x \rfloor}\binom{i+k-1}{i}p^{k}(1-p)^{i}}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.75, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.62, eq1,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.55, tx2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.5, eq2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.45, eq3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.4, eq4,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.255, eq5,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\frac{k}{p}$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{kq}{p^{2}}=\frac{k(1-p)}{p^{2}}$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{2-p}{\sqrt{k(1-p)}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$3+\frac{p^{2}-6p+6}{k(1-p)}$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Hipergeométrica":
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Un experimento aleatorio definido por N procesos de "
                     "Bernoulli de los cuales k son éxitos, se selecciona n "
                     "de ellos "
                     "se define la variable aleatoria discreta X como:")
            texto1 = "X: «Número de éxitos en los n seleccionados»"
            texto2 = "Función de probabilidad de X:"
            texto3 = "Función de probabilidad acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.01, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.83, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.69, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.29, texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$X \quad \backsim \quad \mathit{H}(N,\, k,\, n)$"
            eq1 = r"$\mathrm{p(x)=P(X=x)=}$"
            eq11 = r"$\mathrm{\frac{\binom{k}{x} \binom{N-k}{n-x}}{\binom{N}{n}}}$"
            tx2 = "donde:"
            eq2 = r"$0\;≤\;x\;≤\;n$"
            eq3 = r"$x\;≤\;k$"
            eq4 = r"$n-x\;≤\;N-k$"
            eq5 = r"$\mathrm{F(x)=\sum_{i=0}^{\lfloor x \rfloor}=}$"
            eq51 = r"$\mathrm{\frac{\binom{k}{i} \binom{N-k}{n-i}}{\binom{N}{n}}}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.75, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.59, eq1,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.45, 0.59, eq11,
                                              ha='left', va='center',
                                              size=18, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.50, tx2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.45, eq2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.4, eq3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.35, eq4,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0, 0.20, eq5,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.4, 0.20, eq51,
                                              ha='left', va='center',
                                              size=18, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\frac{kn}{N}$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{kn}{N}(1-\frac{k}{N})(\frac{N-n}{N-1})$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{(N-2k)(N-2n)}{n-2}\sqrt{\frac{N-1}{nk(N-k)(N-n)}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = ". . ."
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=30, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Poisson":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto = ("Un experimento cuyo objetivo es el contar el número "
                     "de éxitos, eventos, ocurrencias sobre un intervalo de "
                     "tiempo, longitud, área, volumen, etc. "
                     "Se define la variable aleatoria discreta X como:")
            texto1 = "X: «Número de éxitos en el intervalo de medición»"
            texto2 = "Función de probabilidad de X:"
            texto3 = "Función de probabilidad acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.02, texto,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(0.5, 0.83, texto1,
                                              ha='center', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.675, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.33, texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$X \quad \backsim \quad \mathcal{P}(\lambda)$"
            eq1 = r"$\mathrm{p(x)=P(X=x)=}$"
            eq11 = r"$\mathrm{\frac{e^{-\lambda}\lambda^{x}}{x!}}$"
            tx2 = "donde:"
            eq2 = r"$\lambda\;>\;0$"
            eq3 = r"$x\;≥\;0$"
            eq4 = r"$\mathrm{P(X≤n)=\sum_{k=0}^{n}}$"
            eq41 = r"$\mathrm{\frac{e^{-\lambda}\lambda^{k}}{k!}}$"
            eq5 = r"$\mathrm{=\frac{\Gamma (n+1,\lambda)}{\Gamma(n+1)}}$"
            eq6 = r"$\mathrm{\Gamma(n+1)=n! \;y\; \Gamma(n+1,\lambda)=\int_{\lambda}^{\infty} \;t^{n} e^{-t} \; dt}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.75, eq0,
                                              ha='center', va='center',
                                              size=11, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.59, eq1,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.45, 0.595, eq11,
                                              ha='left', va='center',
                                              size=15, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.50, tx2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.45, eq2,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.1, 0.4, eq3,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.225, eq4,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.33, 0.23, eq41,
                                              ha='left', va='center',
                                              size=14, wrap=False)
            self.fmpEquation.canvas.axes.text(0.53, 0.23, eq5,
                                              ha='left', va='center',
                                              size=14, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.15, 0.10, eq6,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\lambda$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\lambda$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{1}{\sqrt{\lambda}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$3+\frac{1}{\lambda}$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Normal":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto1 = ("Se dice que una variable aleatoria continua X sigue una "
                     "distribución normal de media µ y desviación estándar σ "
                     "si su función de densidad es: ")
            texto2 = ("Esta distribución tiene forma de campana, simétrica, "
                      "centrada en µ y con anchura proporcional a σ. ")
            texto3 = ("El máximo de la función se encuentra en x=µ. "
                      "La media, la mediana y la moda coinciden en este mismo punto. ")
            texto4 = "Ley Normal Estándar: "
            texto5 = "Cambio de variable: "
            texto6 = "Función de distribución acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.05, texto1,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.65, texto2 + texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.5, texto4,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.38, texto5,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.225, texto6,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq1 = r"$\mathrm{f(x)\,=\,}$"
            eq11 = r"$\mathrm{\frac{1}{\sqrt{2\pi}\sigma}}$"
            eq12 = r"$\mathrm{e^{-(x-\mu)^{2}/2\sigma^{2}}}$"
            #eq13 = r"$\mathrm{x\in(-\infty\, , \, +\infty)}$"
            eq2 = r"$X \quad \backsim \quad \mathcal{N}(\mu \, , \, \sigma^{2})$"
            eq3 = r"$Z \quad \backsim \quad \mathcal{N}(0 \, , \, 1)$"
            eq4 = r"$\mathrm{Z = \frac{X-\mu}{\sigma}}$"
            eq5 = r"$\mathrm{e^{-(t-\mu)^{2}/2\sigma^{2}}\;dt}$"
            eq51 = r"$\mathrm{\int_{-\infty}^{x}}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.025, 0.91, eq1,
                                              ha='left', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.25, 0.9, eq11,
                                              ha='left', va='center',
                                              size=14, wrap=False)
            self.fmpEquation.canvas.axes.text(0.45, 0.92, eq12,
                                              ha='left', va='center',
                                              size=14, wrap=False)
            #self.fmpEquation.canvas.axes.text(0.5, 0.9, eq13,
            #                                  ha='left', va='center',
            #                                  size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.815, eq2,
                                              ha='center', va='center',
                                              size=11, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.445, eq3,
                                              ha='center', va='center',
                                              size=11, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.315, eq4,
                                              ha='center', va='center',
                                              size=13, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.05, 0.13, eq11,
                                              ha='left', va='center',
                                              size=14, wrap=False)
            self.fmpEquation.canvas.axes.text(0.15, 0.14, eq51,
                                              ha='left', va='center',
                                              size=14, wrap=False)
            self.fmpEquation.canvas.axes.text(0.33, 0.14, eq5,
                                              ha='left', va='center',
                                              size=14, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\mu$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\sigma^{2}$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$0$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$3$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Log Normal":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            texto = r"$\mathrm{f(x)=\frac{1}{\sigma x\sqrt{2\pi}}\exp(-\frac{1}{2}(\frac{\log x}{\sigma})^{2})}$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(0.5, 1, texto,
                                              ha='center', va='center',
                                              size=13, wrap=False)

            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$exp(\sigma^2/2)$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=11, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$exp(\sigma^2)[exp(\sigma^2)-1]$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=11, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$(2+p)\sqrt{p-1},p=exp(\sigma^{2})$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=11, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$p^{4}+2p^{3}+3p^{2}-6$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=11, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "t-Student":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto0 = "Función de probabilidad:"
            texto1 = "Por el teorema del límite central: "
            texto2 = r"Si $\bar X$ es la medida de una muestra grande de tamaño n>30 "
            texto3 = r"de una población con media µ y varianza $\sigma^{2}$, entonces "
            texto4 = "Si la muestra es muy pequeña: "
            texto5 = "Primer cambio de variable: "
            texto6 = "Segundo cambio de variable: "
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.1, texto0,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.9, texto1,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.8, texto2 + texto3,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.625, texto4,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.485, texto5,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            self.fmpEquation.canvas.axes.text(-0.1, 0.325, texto6,
                                              ha='left', va='center',
                                              size=10, wrap=True) 
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$\mathrm{\frac{\Gamma(\frac{\nu+1}{2})}{\sqrt{\pi\nu}\;\Gamma(\frac{\nu}{2})[1+\frac{x^{2}}{\nu}]^{\frac{\nu+1}{2}}}}$"
            eq1 = r"$\mathrm{\bar X \quad \backsim \quad \mathcal{N}(\mu, \, \sigma^{2}/n)}$"
            eq2 = r"$\mathrm{\bar X \quad \backsim \quad \mathcal{T}(\mu, \, \sigma^{2}/n)}$"
            eq3 = r"$\mathrm{Z=\frac{\bar X - \mu}{s/\sqrt{n}}}$"
            eq4 = r"$\mathrm{T=\frac{\bar X - \mu}{s/\sqrt{n}}}$"
            tx5 = r"$\nu$ representa los $n$ grados de libertad de la distribución t-Student"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 1, eq0,
                                              ha='center', va='center',
                                              size=17, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.685, eq1,
                                              ha='center', va='center',
                                              size=11, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.565, eq2,
                                              ha='center', va='center',
                                              size=11, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.405, eq3,
                                              ha='center', va='center',
                                              size=13, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.245, eq4,
                                              ha='center', va='center',
                                              size=13, wrap=False)
            self.fmpEquation.canvas.axes.text(-0.1, 0.12, tx5,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$0$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{\nu}{\nu-2},\nu>2$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$0,\nu>3$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$\frac{6}{\nu-4},\nu>4$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Exponencial":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------
            texto1 = ("Una variable aleatoria continua X sigue una distribución exponencial"
                      "de parámetro λ si su función de densidad es:")
            texto2 = "Función de distribución acumulada:"
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.text(-0.1, 1.05, texto1,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            self.fmpEquation.canvas.axes.text(-0.1, 0.75, texto2,
                                              ha='left', va='center',
                                              size=10, wrap=True)
            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------
            eq0 = r"$f(x)\,=\, 0, \quad si\, x\,<\,0$"
            eq1 = r"$f(x)\,=\, \lambda e^{-\lambda x} \quad si\, x\,≥0$"
            eq2 = r"$F(x)\,=\, 0, \quad si\, x\,<\,0$"
            eq3 = r"$F(x)\,=\, 1\,-\, e^{-\lambda x} \quad si\, x\,≥0$"
            # ------------------------------------------------
            self.fmpEquation.canvas.axes.text(0.5, 0.9, eq0,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.85, eq1,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.65, eq2,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.text(0.5, 0.6, eq3,
                                              ha='center', va='center',
                                              size=10, wrap=False)
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\frac{1}{\lambda}$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{1}{\lambda^{2}}$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$2$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$9$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Gamma":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------


            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------


            # ------------------------------------------------
            self.fmpEquation.canvas.axes.clear()
            
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\alpha\beta$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\alpha\beta^{2}$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\frac{2}{\sqrt{\alpha}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$3(1+\frac{2}{\alpha})$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "Chi cuadrado":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------


            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------


            # ------------------------------------------------
            self.fmpEquation.canvas.axes.clear()
            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\nu$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$2\nu$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$\sqrt{\frac{8}{\nu}}$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$\frac{12}{\nu}$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()
        elif option2 == "F":
            # ------------------------------------------------
            # ---------- Información de la función -----------
            # ------------------------------------------------
            # ------------------- Resumen --------------------


            # ------------------------------------------------
            # ------------ Fórmulas, ecuaciones --------------
            # ------------------------------------------------

            # ------------------------------------------------
            self.fmpEquation.canvas.axes.clear()

            self.fmpEquation.canvas.axes.axis([0, 1, 0, 1])
            self.fmpEquation.canvas.axes.set_axis_off()
            self.fmpEquation.canvas.draw()
            # -------------------- Media ---------------------
            self.mean1.canvas.axes.clear()
            eq3 = r"$\frac{\nu_{2}}{\nu_{2}-2},\nu_{2}>2$"
            self.mean1.canvas.axes.text(0.5, 0.5, eq3,
                                        ha='center', va='center',
                                        size=14, wrap=False)
            self.mean1.canvas.axes.axis([0, 1, 0, 1])
            self.mean1.canvas.axes.set_axis_off()
            self.mean1.canvas.draw()
            # ------------------ Varianza --------------------
            self.var1.canvas.axes.clear()
            eq4 = r"$\frac{2\nu_{2}^{2}(\nu_{1}+\nu_{2}-2)}{\nu_{1}(\nu_{2}-2)^{2}(\nu_{2}-4)},\nu_{2}>4$"
            self.var1.canvas.axes.text(0.5, 0.5, eq4,
                                       ha='center', va='center',
                                       size=14, wrap=False)
            self.var1.canvas.axes.axis([0, 1, 0, 1])
            self.var1.canvas.axes.set_axis_off()
            self.var1.canvas.draw()
            # ----------------- Asimetría --------------------
            self.skew1.canvas.axes.clear()
            eq5 = r"$. . .$"
            self.skew1.canvas.axes.text(0.5, 0.5, eq5,
                                        ha='center', va='center',
                                        size=30, wrap=False)
            self.skew1.canvas.axes.axis([0, 1, 0, 1])
            self.skew1.canvas.axes.set_axis_off()
            self.skew1.canvas.draw()
            # ----------------- Curtosis --------------------
            self.kurt1.canvas.axes.clear()
            eq6 = r"$. . .$"
            self.kurt1.canvas.axes.text(0.5, 0.5, eq6,
                                        ha='center', va='center',
                                        size=30, wrap=False)
            self.kurt1.canvas.axes.axis([0, 1, 0, 1])
            self.kurt1.canvas.axes.set_axis_off()
            self.kurt1.canvas.draw()    
                    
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
        elif opcion == "Binomial":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
            # Inputs:
            self.dato3.hide()
            self.info3.clear()
            self.dato1.show()
            self.dato2.show()
            self.dato4.show()
            self.dato5.show()
            self.dato1.setValidator(QIntValidator(1, 999))
            self.info1.setText("n: ")
            self.dato2.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            self.info2.setText("p: ")
            self.dato4.setValidator(QIntValidator(1, 999))
            self.info4.setText("x:")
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
            elif self.countPoints(self.dato1.text()) is True and self.countPoints(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif self.countPoints(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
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
                    x = np.arange(binomial.ppf(0.0001), binomial.ppf(1) + 1)
                    fmp = binomial.pmf(x) # Función de Masa de Probabilidad
                    Fp = binomial.cdf(x)
                    dominio = [np.amin(x) - 0.25, np.amax(x), 0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.25, np.amax(x) + 0.25, 0, 1.02]
                    #Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = binomial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX2.currentText()
                    self.dato4.setEnabled(True)
                    self.dato5.setDisabled(True)
                    if not self.dato4.text():
                        self.alert4.setText("¡Ingrese un número!")
                    elif self.catchComma(self.dato4.text()) is True:
                        self.alert4.setText("¡No ingrese comas!")
                    elif self.catchPoint(self.dato4.text()) is True:
                        self.alert4.setText("¡Ingrese un número!")
                    else:
                        self.alert4.clear()
                        self.alert5.clear()
                        limite = int(self.dato4.text())
                        if typeProbability == 'P(X≤x)':
                            x1 = np.arange(binomial.ppf(0.0001), limite + 1)
                            fp1 = binomial.pmf(x1)
                            prob = binomial.cdf(limite)
                            fp2 = binomial.cdf(x1)
                            d = self.plotRegionDiscrete(x1, fp1, x1, fp2, prob)
                            self.plot2.canvas.axes.hlines(0, np.amin(x1) - 100, np.amin(x1), color='#f00732', linestyle='-', lw=2, alpha=0.5)
                            self.plot2.canvas.draw()
                            self.dato5.setText(str(round(binomial.cdf(limite), 8)))
                        elif typeProbability == 'P(X≥x)':
                            prob = binomial.sf(limite) + binomial.pmf(limite)
                            x1 = np.arange(limite, binomial.ppf(1) + 1)
                            fp1 = binomial.pmf(x1)
                            d = self.plotRegionDiscrete1(x1, fp1, prob)
                            self.dato5.setText(str(round(prob, 8)))
                        elif typeProbability == 'P(X=x)':
                            x2 = float(limite)
                            fp2 = binomial.pmf(x2)
                            self.plot1.canvas.axes.vlines(x2, 0, fp2, colors='#d81c44', linestyle='--', lw=2, alpha=0.5)
                            self.plot1.canvas.axes.plot(x2, fp2, 'ro')
                            self.plot1.canvas.draw()
                            self.dato5.setText(str(round(binomial.pmf(x2), 8)))
        elif opcion == "Poisson":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
            # Inputs: 
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("\u03BB: ")
            self.info2.clear()
            self.info3.clear()
            self.dato4.setValidator(QIntValidator(1, 999))
            self.info4.setText("x:")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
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
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = poisson.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX2.currentText()
                    self.dato4.setEnabled(True)
                    self.dato5.setDisabled(True)
                    if not self.dato4.text():
                        self.alert4.setText("¡Ingrese un número!")
                    elif self.catchComma(self.dato4.text()) is True:
                        self.alert4.setText("¡No ingrese comas!")
                    elif self.catchPoint(self.dato4.text()) is True:
                        self.alert4.setText("¡Ingrese un número!")
                    else:
                        self.alert4.clear()
                        self.alert5.clear()
                        limite = int(self.dato4.text())
                        if limite > int(poisson.ppf(0.9999999)) or limite < int(poisson.ppf(0.000001)):
                            self.alert4.setText("¡Ingrese un número dentro de la funcion!")
                        else:
                            if typeProbability == 'P(X≤x)':
                                x1 = np.arange(poisson.ppf(0.000001), limite + 1)
                                fp1 = poisson.pmf(x1)
                                prob = poisson.cdf(limite)
                                fp2 = poisson.cdf(x1)
                                d = self.plotRegionDiscrete(x1, fp1, x1, fp2, prob)
                                self.plot2.canvas.axes.hlines(0, np.amin(x1) - 100, np.amin(x1), color='#f00732', linestyle='-', lw=2, alpha=0.5)
                                self.plot2.canvas.draw()
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':                               
                                prob = poisson.sf(limite) + poisson.pmf(limite)
                                x1 = np.arange(limite, poisson.ppf(0.999999) + 1)
                                fp1 = poisson.pmf(x1)
                                d = self.plotRegionDiscrete1(x1, fp1, prob)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = float(limite)
                                fp2 = poisson.pmf(x2)
                                self.plot1.canvas.axes.vlines(x2, 0, fp2, colors='#d81c44', linestyle='--', lw=2, alpha=0.5)
                                self.plot1.canvas.axes.plot(x2, fp2, 'ro')
                                self.plot1.canvas.draw()
                                self.dato5.setText(str(round(fp2, 8)))
        elif opcion == "Geométrica I":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
            # Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("p: ")
            self.info2.clear()
            self.info3.clear()
            self.dato4.setValidator(QIntValidator(1, 999))
            self.info4.setText("x:")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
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
                    dominio = [np.amin(x) - 2.300, np.amax(x) + 0.050,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 2.300, np.amax(x) + 0.250,
                             0, 1.02]
                    #Imprimir datos:
                    a = self.printTable(x - 2, fmp, Fp)
                    mean, var, skew, kurt = geometrica.stats(moments='mvsk')
                    b = self.printMoments(mean - 2, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x - 2, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX2.currentText()
                    self.dato4.setEnabled(True)
                    self.dato5.setDisabled(True)
                    if not self.dato4.text():
                        self.alert4.setText("¡Ingrese un número!")
                    elif self.catchComma(self.dato4.text()) is True:
                        self.alert4.setText("¡No ingrese comas!")
                    elif self.catchPoint(self.dato4.text()) is True:
                        self.alert4.setText("¡Ingrese un número!")
                    else:
                        self.alert4.clear()
                        self.alert5.clear()
                        limite = int(self.dato4.text()) + 2
                        if limite > int(geometrica.ppf(0.9999)) or limite < int(geometrica.ppf(0.0001)):
                            self.alert4.setText("¡Ingrese un número dentro de la funcion!")
                        else:
                            if typeProbability == 'P(X≤x)':
                                x1 = np.arange(geometrica.ppf(0.0001), limite + 1)
                                fp1 = geometrica.pmf(x1)
                                prob = geometrica.cdf(limite)
                                fp2 = geometrica.cdf(x1)
                                d = self.plotRegionDiscrete(x1 - 2, fp1, x1 - 2, fp2, prob)
                                self.plot2.canvas.axes.hlines(0, np.amin(x1) - 100, np.amin(x1) - 2, color='#f00732', linestyle='-', lw=2, alpha=0.5)
                                self.plot2.canvas.draw()
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = geometrica.sf(limite) + geometrica.pmf(limite)
                                x1 = np.arange(limite, geometrica.ppf(0.9999))
                                fp1 = geometrica.pmf(x1)
                                d = self.plotRegionDiscrete1(x1 - 2, fp1, prob)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = float(limite)
                                fp2 = geometrica.pmf(x2)
                                self.plot1.canvas.axes.vlines(x2 - 2, 0, fp2, colors='#d81c44', linestyle='--', lw=2, alpha=0.5)
                                self.plot1.canvas.axes.plot(x2 - 2, fp2, 'ro')
                                self.plot1.canvas.draw()
                                self.dato5.setText(str(round(fp2, 8)))
        elif opcion == "Geométrica II":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
            # Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("p: ")
            self.info2.clear()
            self.info3.clear()
            self.dato4.setValidator(QIntValidator(1, 999))
            self.info4.setText("x:")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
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
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = geometrica.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX2.currentText()
                    self.dato4.setEnabled(True)
                    self.dato5.setDisabled(True)
                    if not self.dato4.text():
                        self.alert4.setText("¡Ingrese un número!")
                    elif self.catchComma(self.dato4.text()) is True:
                        self.alert4.setText("¡No ingrese comas!")
                    elif self.catchPoint(self.dato4.text()) is True:
                        self.alert4.setText("¡Ingrese un número!")
                    else:
                        self.alert4.clear()
                        self.alert5.clear()
                        limite = int(self.dato4.text()) + 2
                        if limite > int(geometrica.ppf(0.9999)) + 2 or limite < int(geometrica.ppf(0.0001)) + 2:
                            self.alert4.setText("¡Ingrese un número dentro de la funcion!")
                        else:
                            if typeProbability == 'P(X≤x)':
                                x1 = np.arange(geometrica.ppf(0.0001), limite)
                                fp1 = geometrica.pmf(x1 - 1)
                                prob = geometrica.cdf(limite - 2)
                                fp2 = geometrica.cdf(x1 - 1)
                                d = self.plotRegionDiscrete(x1 - 1, fp1, x1 - 1, fp2, prob)
                                self.plot2.canvas.axes.hlines(0, np.amin(x1) - 100, np.amin(x1) - 2, color='#f00732', linestyle='-', lw=2, alpha=0.5)
                                self.plot2.canvas.draw()
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = geometrica.sf(limite - 2) + geometrica.pmf(limite - 2)
                                x1 = np.arange(limite, geometrica.ppf(0.9999) + 2)
                                fp1 = geometrica.pmf(x1 - 2)
                                d = self.plotRegionDiscrete1(x1 - 2, fp1, prob)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = float(limite)
                                fp2 = geometrica.pmf(x2 - 2)
                                self.plot1.canvas.axes.vlines(x2 - 2, 0, fp2, colors='#d81c44', linestyle='--', lw=2, alpha=0.5)
                                self.plot1.canvas.axes.plot(x2 - 2, fp2, 'ro')
                                self.plot1.canvas.draw()
                                self.dato5.setText(str(round(fp2, 8)))
        elif opcion == "Bernoulli":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
            # Inputs: 
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("p: ")
            self.info2.clear()
            self.info3.clear()
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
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
                    # Graficando Bernoulli
                    name = "Bernoulli"
                    bernoulli = stats.bernoulli(p) # Distribución
                    x = np.arange(0, 2)
                    fmp = bernoulli.pmf(x) # Función de Masa de Probabilidad
                    Fp = bernoulli.cdf(x)
                    dominio = [np.amin(x) - 1.5, np.amax(x) + 1.5,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 1.5, np.amax(x) + 1.5,
                             0, 1.02]
                    # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = bernoulli.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x, fmp, Fp, dominio, rango, name)
        elif opcion == "Binomial Negativa I":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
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
            self.dato4.setValidator(QIntValidator(1, 999))
            self.info4.setText("x:")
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
            elif self.countPoints(self.dato1.text()) is True and self.countPoints(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif self.countPoints(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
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
                    dominio = [np.amin(x) - 1.25, np.amax(x) + 0.1,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 1.25, np.amax(x) + 0.25,
                             0, 1.02]
                    # Imprimir datos:
                    a = self.printTable(x - 1, fmp, Fp)
                    mean, var, skew, kurt = nbinomial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x - 1, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX2.currentText()
                    self.dato4.setEnabled(True)
                    self.dato5.setDisabled(True)
                    if not self.dato4.text():
                        self.alert4.setText("¡Ingrese un número!")
                    elif self.catchComma(self.dato4.text()) is True:
                        self.alert4.setText("¡No ingrese comas!")
                    elif self.catchPoint(self.dato4.text()) is True:
                        self.alert4.setText("¡Ingrese un número!")
                    else:
                        self.alert4.clear()
                        self.alert5.clear()
                        limite = int(self.dato4.text())
                        if limite > int(nbinomial.ppf(0.9999) + 1) or limite < int(nbinomial.ppf(0.0001) - 1):
                            self.alert4.setText("¡Ingrese un número dentro de la funcion!")
                        else:
                            if typeProbability == 'P(X≤x)':
                                x1 = np.arange(nbinomial.ppf(0.0001) - 1, limite + 1)
                                fp1 = nbinomial.pmf(x1 + 1)
                                prob = nbinomial.cdf(limite + 1)
                                fp2 = nbinomial.cdf(x1 + 1)
                                d = self.plotRegionDiscrete(x1, fp1, x1, fp2, prob)
                                self.plot2.canvas.axes.hlines(0, np.amin(x1) - 100, np.amin(x1), color='#f00732', linestyle='-', lw=2, alpha=0.5)
                                self.plot2.canvas.draw()
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = nbinomial.sf(limite + 1) + nbinomial.pmf(limite + 1)
                                x1 = np.arange(limite + 1, nbinomial.ppf(0.9999) + 1)
                                fp1 = nbinomial.pmf(x1)
                                d = self.plotRegionDiscrete1(x1 - 1, fp1, prob)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = limite + 1
                                fp2 = nbinomial.pmf(x2)
                                self.plot1.canvas.axes.vlines(x2 - 1, 0, fp2, colors='#d81c44', linestyle='--', lw=2, alpha=0.5)
                                self.plot1.canvas.axes.plot(x2 - 1, fp2, 'ro')
                                self.plot1.canvas.draw()
                                self.dato5.setText(str(round(fp2, 8)))
        elif opcion == "Binomial Negativa II":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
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
            self.dato4.setValidator(QIntValidator(1, 999))
            self.info4.setText("x:")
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
            elif self.countPoints(self.dato1.text()) is True and self.countPoints(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif self.countPoints(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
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
                    dominio = [np.amin(x) + k - 0.25, np.amax(x) + k,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) + k - 1, np.amax(x) + k + 0.25,
                             0, 1.05]
                    # Imprimir datos:
                    a = self.printTable(x + k, fmp, Fp)
                    mean, var, skew, kurt = nbinomial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x + k, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX2.currentText()
                    self.dato4.setEnabled(True)
                    self.dato5.setDisabled(True)
                    if not self.dato4.text():
                        self.alert4.setText("¡Ingrese un número!")
                    elif self.catchComma(self.dato4.text()) is True:
                        self.alert4.setText("¡No ingrese comas!")
                    elif self.catchPoint(self.dato4.text()) is True:
                        self.alert4.setText("¡Ingrese un número!")
                    else:
                        self.alert4.clear()
                        self.alert5.clear()
                        limite = int(self.dato4.text())
                        if limite > int(nbinomial.ppf(0.9999) + k) or limite < int(nbinomial.ppf(0.0001)):
                            self.alert4.setText("¡Ingrese un número dentro de la funcion!")
                        else:
                            if typeProbability == 'P(X≤x)':
                                x1 = np.arange(nbinomial.ppf(0.0001) + k, limite + 1)
                                fp1 = nbinomial.pmf(x1 - k)
                                prob = nbinomial.cdf(limite - k)
                                fp2 = nbinomial.cdf(x1 - k)
                                d = self.plotRegionDiscrete(x1, fp1, x1, fp2, prob)
                                self.plot2.canvas.axes.hlines(0, np.amin(x1) - 100, np.amin(x1), color='#f00732', linestyle='-', lw=2, alpha=0.5)
                                self.plot2.canvas.draw()
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = nbinomial.sf(limite - k) + nbinomial.pmf(limite - k)
                                x1 = np.arange(limite - k, nbinomial.ppf(0.9999) + k)
                                fp1 = nbinomial.pmf(x1)
                                d = self.plotRegionDiscrete1(x1 + k, fp1, prob)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = limite - k
                                fp2 = nbinomial.pmf(x2)
                                self.plot1.canvas.axes.vlines(x2 + k, 0, fp2, colors='#d81c44', linestyle='--', lw=2, alpha=0.5)
                                self.plot1.canvas.axes.plot(x2 + k, fp2, 'ro')
                                self.plot1.canvas.draw()
                                self.dato5.setText(str(round(fp2, 8)))
        elif opcion == "Hipergeométrica":
            # Comboxes:
            self.probX.hide()
            self.probX2.show()
            self.probX3.hide()
            self.funcion.hide()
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
            self.info1.setText("a: ")
            self.dato2.setValidator(QIntValidator(1, 999))
            self.info2.setText("n: ")
            self.dato3.setValidator(QIntValidator(1, 999))
            self.info3.setText("N: ")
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
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True and self.catchComma(self.dato3.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.setText("¡Ingrese un número!")
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.clear()
            elif self.catchComma(self.dato1.text()) is True and self.catchComma(self.dato3.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
                self.alert3.setText("¡Ingrese un número!")
            elif self.catchComma(self.dato2.text()) is True and self.catchComma(self.dato3.text()) is True:
                self.alert1.clear()
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.setText("¡Ingrese un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
                self.alert3.clear()
            elif self.catchComma(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
                self.alert3.clear()
            elif self.catchComma(self.dato3.text()) is True:
                self.alert3.setText("¡Ingrese un número!")
                self.alert1.clear()
                self.alert2.clear()
            elif self.catchPoint(self.dato1.text()) is True and self.catchPoint(self.dato2.text()) is True and self.catchPoint(self.dato3.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.setText("¡Ingrese un número!")
            elif self.catchPoint(self.dato1.text()) is True and self.catchPoint(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.clear()
            elif self.catchPoint(self.dato1.text()) is True and self.catchPoint(self.dato3.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
                self.alert3.setText("¡Ingrese un número!")
            elif self.catchPoint(self.dato2.text()) is True and self.catchPoint(self.dato3.text()) is True:
                self.alert1.clear()
                self.alert2.setText("¡Ingrese un número!")
                self.alert3.setText("¡Ingrese un número!")
            elif self.catchPoint(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
                self.alert3.clear()
            elif self.catchPoint(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
                self.alert1.clear()
                self.alert3.clear()
            elif self.catchPoint(self.dato3.text()) is True:
                self.alert3.setText("¡Ingrese un número!")
                self.alert1.clear()
                self.alert2.clear()
            else:
                self.alert1.clear()
                self.alert2.clear()
                self.alert3.clear()
                a = int(self.dato1.text())
                n = int(self.dato2.text())
                N = int(self.dato3.text())
                if a == 0 and n == 0 and N == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.setText("Ingrese un número diferente de 0")
                elif a == 0 and n == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.clear()
                elif n == 0 and N == 0:
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.setText("Ingrese un número diferente de 0")
                    self.alert1.clear()
                elif a == 0 and N == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert3.setText("Ingrese un número diferente de 0")
                    self.alert2.clear()
                elif a == 0:
                    self.alert1.setText("Ingrese un número diferente de 0")
                    self.alert3.clear()
                    self.alert2.clear()
                elif n == 0:
                    self.alert2.setText("Ingrese un número diferente de 0")
                    self.alert3.clear()
                    self.alert1.clear()
                elif N == 0:
                    self.alert3.setText("Ingrese un número diferente de 0")
                    self.alert2.clear()
                    self.alert1.clear()
                elif N < n and N < a:
                    self.alert2.setText("M \u2265 n")
                    self.alert3.setText("M \u2265 N")
                    self.alert2.clear()
                    self.plot1.canvas.axes.clear()
                elif N < a:
                    self.alert2.setText("M \u2265 n")
                    self.alert3.clear()
                    self.alert1.clear()
                    self.plot1.canvas.axes.clear()
                elif N < n:
                    self.alert3.setText("M \u2265 N")
                    self.alert1.clear()
                    self.alert2.clear()
                    self.plot1.canvas.axes.clear()
                else:
                    self.alert1.clear()
                    self.alert2.clear()
                    self.alert3.clear()
                    # Graficando Hipergeométrica: 
                    name = "Hipergeométrica"
                    hipergeometrica = stats.hypergeom(N, a, n) # Distribución
                    x = np.arange(0, a+1)
                    fmp = hipergeometrica.pmf(x) # Función de Masa de Probabilidad
                    Fp = hipergeometrica.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                               0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.25,
                             0, 1.02]
                    # Imprimir datos:
                    a1 = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = hipergeometrica.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbDiscreteFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX2.currentText()
                    self.dato4.setEnabled(True)
                    self.dato5.setDisabled(True)
                    if not self.dato4.text():
                        self.alert4.setText("¡Ingrese un número!")
                    elif self.catchComma(self.dato4.text()) is True:
                        self.alert4.setText("¡No ingrese comas!")
                    elif self.catchPoint(self.dato4.text()) is True:
                        self.alert4.setText("¡Ingrese un número!")
                    else:
                        self.alert4.clear()
                        self.alert5.clear()
                        limite = int(self.dato4.text())
                        if typeProbability == 'P(X≤x)':
                            x1 = np.arange(0, limite + 1)
                            fp1 = hipergeometrica.pmf(x1)
                            prob = hipergeometrica.cdf(limite)
                            fp2 = hipergeometrica.cdf(x1)
                            d = self.plotRegionDiscrete(x1, fp1, x1, fp2, prob)
                            self.plot2.canvas.axes.hlines(0, np.amin(x1) - 100, np.amin(x1), color='#f00732', linestyle='-', lw=2, alpha=0.5)
                            self.plot2.canvas.draw()
                            self.dato5.setText(str(round(prob, 8)))
                        elif typeProbability == 'P(X≥x)':
                            prob = hipergeometrica.sf(limite) + hipergeometrica.pmf(limite)
                            x1 = np.arange(limite, a + 1)
                            fp1 = hipergeometrica.pmf(x1)
                            d = self.plotRegionDiscrete1(x1, fp1, prob)
                            self.dato5.setText(str(round(prob, 8)))
                        elif typeProbability == 'P(X=x)':
                            x2 = limite
                            fp2 = hipergeometrica.pmf(x2)
                            self.plot1.canvas.axes.vlines(x2, 0, fp2, colors='#d81c44', linestyle='--', lw=2, alpha=0.5)
                            self.plot1.canvas.axes.plot(x2, fp2, 'ro')
                            self.plot1.canvas.draw()
                            self.dato5.setText(str(round(fp2, 8)))
        elif opcion == "Normal":
            # Comboxes:
            self.probX.show()
            self.probX2.hide()
            self.probX3.hide()
            self.funcion.show()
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
            elif self.countPoints(self.dato1.text()) is True and self.countPoints(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif self.countPoints(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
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
                    # Graficando Normal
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
                    # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = normal.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbContinueFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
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
                        elif self.countPoints(self.dato5.text()) is True:
                            self.alert5.setText("¡Ingrese un número!")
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
                                    point1 = [normal.ppf(limite), normal.pdf(normal.ppf(limite))]
                                    point2 = [normal.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(normal.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(normal.ppf(1 - limite), normal.ppf(0.9999), 100)
                                    fp2 = normal.pdf(x2)
                                    point1 = [normal.ppf(1 - limite), normal.pdf(normal.ppf(1 - limite))]
                                    point2 = [normal.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(normal.ppf(1 - limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    x2 = np.linspace(normal.ppf(0.0001), normal.ppf(limite / 2), 100)
                                    x3 = np.linspace(normal.ppf(1 - limite / 2), normal.ppf(0.9999), 100)
                                    fp2 = normal.pdf(x2)
                                    fp3 = normal.pdf(x3)
                                    point1 = [normal.ppf(limite / 2), normal.pdf(normal.ppf(limite / 2))]
                                    point2 = [normal.ppf(1 - limite / 2), normal.pdf(normal.ppf(1 - limite / 2))]
                                    point3 = [normal.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point3, typeProbability)
                                    e = self.plotRegion(x3, fp3, point2, point3, typeProbability)
                                    self.dato4.setText(str(normal.ppf(limite / 2)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato4.text()) is True:
                            self.alert4.setText("¡Ingrese un número!")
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
                                    point1 = [limite, normal.pdf(limite)]
                                    point2 = [limite, normal.cdf(limite)]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(normal.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, normal.ppf(0.9999), 100)
                                    fp2 = normal.pdf(x2)
                                    value = normal.cdf(limite)
                                    point1 = [limite, normal.pdf(limite)]
                                    point2 = [normal.ppf(1 - value), 1 - value]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(1 - normal.cdf(limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    value = normal.cdf(limite)
                                    if value < 0.5:
                                        x2 = np.linspace(normal.ppf(0.0001), normal.ppf(value), 100)
                                        x3 = np.linspace(normal.ppf(1 - value), normal.ppf(0.9999), 100)
                                        fp2 = normal.pdf(x2)
                                        fp3 = normal.pdf(x3)
                                        point1 = [normal.ppf(value), normal.pdf(normal.ppf(value))]
                                        point2 = [normal.ppf(1 - value), normal.pdf(normal.ppf(1 - value))]
                                        point3 = [normal.ppf(2*value), 2 * value]
                                        d = self.plotRegion(x2, fp2, point1, point3, typeProbability)
                                        e = self.plotRegion(x3, fp3, point2, point3, typeProbability)
                                        self.dato5.setText(str(2*value))
                                    else:
                                        x2 = np.linspace(normal.ppf(0.0001), normal.ppf(1 - value), 100)
                                        x3 = np.linspace(normal.ppf(value), normal.ppf(0.9999), 100)
                                        fp2 = normal.pdf(x2)
                                        fp3 = normal.pdf(x3)
                                        point1 = [normal.ppf(value), normal.pdf(normal.ppf(value))]
                                        point2 = [normal.ppf(1 - value), normal.pdf(normal.ppf(1 - value))]
                                        point3 = [normal.ppf(2 * (1 - value)),2 * (1 - value)]
                                        d = self.plotRegion(x2, fp2, point1, point3, typeProbability)
                                        e = self.plotRegion(x3, fp3, point2, point3, typeProbability)
                                        self.dato5.setText(str(2 * (1 - value)))
                        
        elif opcion == "Log Normal":
            # Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            self.funcion.show()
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
            elif self.countPoints(self.dato1.text()) is True and self.countPoints(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif self.countPoints(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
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
                    # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = logNormal.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbContinueFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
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
                        elif self.countPoints(self.dato5.text()) is True:
                            self.alert5.setText("¡Ingrese un número!")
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
                                    point1 = [logNormal.ppf(limite), logNormal.pdf(logNormal.ppf(limite))]
                                    point2 = [logNormal.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(logNormal.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(logNormal.ppf(1 - limite), logNormal.ppf(0.9999), 100)
                                    fp2 = logNormal.pdf(x2)
                                    point1 = [logNormal.ppf(1 - limite), logNormal.pdf(logNormal.ppf(1 - limite))]
                                    point2 = [logNormal.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(logNormal.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato4.text()) is True:
                            self.alert4.setText("¡Ingrese un número!")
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
                                    point1 = [limite, logNormal.pdf(limite)]
                                    point2 = [limite, logNormal.cdf(limite)]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(logNormal.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, logNormal.ppf(0.9999), 100)
                                    fp2 = logNormal.pdf(x2)
                                    value = logNormal.cdf(limite)
                                    point1 = [limite, logNormal.pdf(limite)]
                                    point2 = [logNormal.ppf(1 - value), 1 - value]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(1 - logNormal.cdf(limite)))
        elif opcion == "Exponencial":
            #Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            self.funcion.show()
            #Inputs:
            self.dato1.show()
            self.dato2.hide()
            self.dato3.hide()
            self.dato4.show()
            self.dato5.show()
            self.info1.setText("\u03bb: ")
            self.info2.clear()
            self.info3.clear()
            self.info4.setText("x: ")
            self.dato1.setValidator(QDoubleValidator(0.0000001, 0.9999999, 7))
            if not self.dato1.text():
                self.alert1.setText("¡Ingresa un número!")
            elif self.catchComma(self.dato1.text()) is True:
                self.alert1.setText("¡No ingrese comas!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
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
                    exponencial = stats.expon(scale=1/beta)
                    x = np.linspace(exponencial.ppf(0),
                                    exponencial.ppf(0.9999), 100)
                    fmp = exponencial.pdf(x) # Función de Masa de Probabilidad
                    Fp = exponencial.cdf(x)
                    dominio = [np.amin(x) - 0.025, np.amax(x) + 0.025,
                              0, np.amax(fmp) + 0.05]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.02]
                    # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = exponencial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbContinueFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
                    self.calculadora.show()
                    typeProbability = self.probX3.currentText()
                    option = self.funcion.currentText()
                    option = self.funcion.currentText()
                    if option == 'Probabilidad':
                        self.dato4.setDisabled(True)
                        self.dato5.setEnabled(True)
                        if not self.dato5.text():
                            self.alert5.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato5.text()) is True:
                            self.alert5.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato5.text()) is True:
                            self.alert5.setText("¡Ingrese un número!")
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
                                    point1 = [exponencial.ppf(limite), exponencial.pdf(exponencial.ppf(limite))]
                                    point2 = [exponencial.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(exponencial.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(exponencial.ppf(1 - limite), exponencial.ppf(0.9999), 100)
                                    fp2 = exponencial.pdf(x2)
                                    point1 = [exponencial.ppf(1 - limite), exponencial.pdf(exponencial.ppf(1 - limite))]
                                    point2 = [exponencial.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(exponencial.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato4.text()) is True:
                            self.alert4.setText("¡Ingrese un número!")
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
                                    point1 = [limite, exponencial.pdf(limite)]
                                    point2 = [limite, exponencial.cdf(limite)]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(exponencial.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, exponencial.ppf(0.9999), 100)
                                    fp2 = exponencial.pdf(x2)
                                    value = exponencial.cdf(limite)
                                    point1 = [limite, exponencial.pdf(limite)]
                                    point2 = [exponencial.ppf(1 - value), 1 - value]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(1 - exponencial.cdf(limite)))
        elif opcion == "Gamma":
            #Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            self.funcion.show()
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
            elif self.countPoints(self.dato1.text()) is True and self.countPoints(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif self.countPoints(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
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
                    # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = gamma.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbContinueFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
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
                        elif self.countPoints(self.dato5.text()) is True:
                            self.alert5.setText("¡Ingrese un número!")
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
                                    point1 = [gamma.ppf(limite), gamma.pdf(gamma.ppf(limite))]
                                    point2 = [gamma.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(gamma.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(gamma.ppf(1 - limite), gamma.ppf(0.9999), 100)
                                    fp2 = gamma.pdf(x2)
                                    point1 = [gamma.ppf(1 - limite), gamma.pdf(gamma.ppf(1 - limite))]
                                    point2 = [gamma.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(gamma.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato4.text()) is True:
                            self.alert4.setText("¡Ingrese un número!")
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
                                    point1 = [limite, gamma.pdf(limite)]
                                    point2 = [limite, gamma.cdf(limite)]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(gamma.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, gamma.ppf(0.9999), 100)
                                    fp2 = gamma.pdf(x2)
                                    value = gamma.cdf(limite)
                                    point1 = [limite, gamma.pdf(limite)]
                                    point2 = [gamma.ppf(1 - value), 1 - value]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(1 - gamma.cdf(limite)))
        elif opcion == "Chi cuadrado":
            #Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            self.funcion.show()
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
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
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
                              0, np.amax(fmp) + 0.015]
                    rango = [np.amin(x) - 0.025, np.amax(x) + 0.05,
                              0, 1.05]
                    # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = chiC.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbContinueFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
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
                        elif self.countPoints(self.dato5.text()) is True:
                            self.alert5.setText("¡Ingrese un número!")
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
                                    point1 = [chiC.ppf(limite), chiC.pdf(chiC.ppf(limite))]
                                    point2 = [chiC.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(chiC.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(chiC.ppf(1 - limite), chiC.ppf(0.9999), 100)
                                    fp2 = chiC.pdf(x2)
                                    point1 = [chiC.ppf(1 - limite), chiC.pdf(chiC.ppf(1 - limite))]
                                    point2 = [chiC.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(chiC.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato4.text()) is True:
                            self.alert4.setText("¡Ingrese un número!")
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
                                    point1 = [limite, chiC.pdf(limite)]
                                    point2 = [limite, chiC.cdf(limite)]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(chiC.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, chiC.ppf(0.9999), 100)
                                    fp2 = chiC.pdf(x2)
                                    value = chiC.cdf(limite)
                                    point1 = [limite, chiC.pdf(limite)]
                                    point2 = [chiC.ppf(1 - value), 1 - value]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(1 - chiC.cdf(limite)))
        elif opcion == "t-Student":
            # Comboxes:
            self.probX.show()
            self.probX2.hide()
            self.probX3.hide()
            self.funcion.show()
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
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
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
                    # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = t.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbContinueFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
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
                        elif self.countPoints(self.dato5.text()) is True:
                            self.alert5.setText("¡Ingrese un número!")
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
                                    point1 = [t.ppf(limite), t.pdf(t.ppf(limite))]
                                    point2 = [t.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(t.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(t.ppf(1 - limite), t.ppf(0.9999), 100)
                                    fp2 = t.pdf(x2)
                                    point1 = [t.ppf(1 - limite), t.pdf(t.ppf(1 - limite))]
                                    point2 = [t.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(t.ppf(1 - limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    x2 = np.linspace(t.ppf(0.0001), t.ppf(limite / 2), 100)
                                    x3 = np.linspace(t.ppf(1 - limite / 2), t.ppf(0.9999), 100)
                                    fp2 = t.pdf(x2)
                                    fp3 = t.pdf(x3)
                                    point1 = [t.ppf(limite / 2), t.pdf(normal.ppf(limite / 2))]
                                    point2 = [t.ppf(1 - limite / 2), t.pdf(normal.ppf(1 - limite / 2))]
                                    point3 = [t.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point3, typeProbability)
                                    e = self.plotRegion(x3, fp3, point2, point3, typeProbability)
                                    self.dato4.setText(str(t.ppf(limite / 2)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato4.text()) is True:
                            self.alert4.setText("¡Ingrese un número!")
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
                                    point1 = [limite, t.pdf(limite)]
                                    point2 = [limite, t.cdf(limite)]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(t.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, t.ppf(0.9999), 100)
                                    fp2 = t.pdf(x2)
                                    value = t.cdf(limite)
                                    point1 = [limite, t.pdf(limite)]
                                    point2 = [t.ppf(1 - value), 1 - value]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(1 - t.cdf(limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    value = t.cdf(limite)
                                    if value < 0.5:
                                        x2 = np.linspace(t.ppf(0.0001), t.ppf(value), 100)
                                        x3 = np.linspace(t.ppf(1 - value), t.ppf(0.9999), 100)
                                        fp2 = t.pdf(x2)
                                        fp3 = t.pdf(x3)
                                        point1 = [t.ppf(value), t.pdf(t.ppf(value))]
                                        point2 = [t.ppf(1 - value), t.pdf(t.ppf(1 - value))]
                                        point3 = [t.ppf(2*value), 2 * value]
                                        d = self.plotRegion(x2, fp2, point1, point3, typeProbability)
                                        e = self.plotRegion(x3, fp3, point2, point3, typeProbability)
                                        self.dato5.setText(str(2*value))
                                    else:
                                        x2 = np.linspace(t.ppf(0.0001), t.ppf(1 - value), 100)
                                        x3 = np.linspace(t.ppf(value), t.ppf(0.9999), 100)
                                        fp2 = t.pdf(x2)
                                        fp3 = t.pdf(x3)
                                        point1 = [t.ppf(value), t.pdf(t.ppf(value))]
                                        point2 = [t.ppf(1 - value), t.pdf(t.ppf(1 - value))]
                                        point3 = [t.ppf(2 * (1 - value)),2 * (1 - value)]
                                        d = self.plotRegion(x2, fp2, point1, point3, typeProbability)
                                        e = self.plotRegion(x3, fp3, point2, point3, typeProbability)
                                        self.dato5.setText(str(2 * (1 - value)))
        elif opcion == "F":
            # Comboxes:
            self.probX.hide()
            self.probX2.hide()
            self.probX3.show()
            self.funcion.show()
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
            elif self.countPoints(self.dato1.text()) is True and self.countPoints(self.dato2.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.setText("¡Ingrese un número!")
            elif self.countPoints(self.dato1.text()) is True:
                self.alert1.setText("¡Ingrese un número!")
                self.alert2.clear()
            elif self.countPoints(self.dato2.text()) is True:
                self.alert2.setText("¡Ingrese un número!")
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
                     # Imprimir datos:
                    a = self.printTable(x, fmp, Fp)
                    mean, var, skew, kurt = f.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
                    # Gráficas:
                    c = self.plotProbContinueFunction(x, fmp, Fp, dominio, rango, name)
                    # Calculadora:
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
                        elif self.countPoints(self.dato5.text()) is True:
                            self.alert5.setText("¡Ingrese un número!")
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
                                    point1 = [f.ppf(limite), f.pdf(f.ppf(limite))]
                                    point2 = [f.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(f.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(f.ppf(1 - limite), f.ppf(0.9999), 100)
                                    fp2 = f.pdf(x2)
                                    point1 = [f.ppf(1 - limite), f.pdf(f.ppf(1 - limite))]
                                    point2 = [f.ppf(limite), limite]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato4.setText(str(f.ppf(1 - limite)))
                    elif option == 'Inverso':
                        self.dato4.setEnabled(True)
                        self.dato5.setDisabled(True)
                        if not self.dato4.text():
                            self.alert4.setText("¡Ingrese un número!")
                        elif self.catchComma(self.dato4.text()) is True:
                            self.alert4.setText("¡No ingrese comas!")
                        elif self.countPoints(self.dato4.text()) is True:
                            self.alert4.setText("¡Ingrese un número!")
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
                                    point1 = [limite, f.pdf(limite)]
                                    point2 = [limite, f.cdf(limite)]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(f.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    x2 = np.linspace(limite, f.ppf(0.9999), 100)
                                    fp2 = f.pdf(x2)
                                    value = f.cdf(limite)
                                    point1 = [limite, f.pdf(limite)]
                                    point2 = [f.ppf(1 - value), 1 - value]
                                    d = self.plotRegion(x2, fp2, point1, point2, typeProbability)
                                    self.dato5.setText(str(1 - f.cdf(limite)))


app = QApplication([])
window = MatplotlibWidget()
window.show()
app.exec_()
