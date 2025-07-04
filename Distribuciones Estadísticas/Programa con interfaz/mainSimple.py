# ------------------------------------------------------
# ---------------------- main.py -----------------------
# ------------------------------------------------------

from PyQt5.QtWidgets import *
from PyQt5.uic import loadUi
from PyQt5.QtCore import *
from PyQt5.QtGui import QIntValidator, QDoubleValidator
from scipy import stats

class CalculadoraEstadistica(QMainWindow):

    def __init__(self):

        QMainWindow.__init__(self)

        loadUi("interfazSimple.ui", self)

        self.setWindowTitle("Distribuciones Estadísticas")

        self.distribuciones.currentTextChanged.connect(self.clearData)
        self.calcular.clicked.connect(self.menuDist)
        self.graficar.clicked.connect(self.menuDist)
        self.distribuciones.currentTextChanged.connect(self.menuDist)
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
    
    def printMoments(self, mean, var, skew, kurt):
        self.infoFunction.setText("Media:\t" + str(mean) + "\n" +
                                  "Varianza:\t" + str(var) + "\n" +
                                  "Asimetría:\t" + str(skew) + "\n" +
                                  "Curtosis:\t" + str(kurt + 3))
        return True
                    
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
                    #Imprimir datos:
                    mean, var, skew, kurt = binomial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                            self.dato5.setText(str(round(binomial.cdf(limite), 8)))
                        elif typeProbability == 'P(X≥x)':
                            prob = binomial.sf(limite) + binomial.pmf(limite)
                            self.dato5.setText(str(round(prob, 8)))
                        elif typeProbability == 'P(X=x)':
                            x2 = float(limite)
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
                    #Imprimir datos:
                    mean, var, skew, kurt = poisson.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                prob = poisson.cdf(limite)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':                               
                                prob = poisson.sf(limite) + poisson.pmf(limite)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = float(limite)
                                fp2 = poisson.pmf(x2)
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
                    mean, var, skew, kurt = geometrica.stats(moments='mvsk')
                    b = self.printMoments(mean - 2, var, skew, kurt)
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
                                prob = geometrica.cdf(limite)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = geometrica.sf(limite) + geometrica.pmf(limite)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = float(limite)
                                fp2 = geometrica.pmf(x2)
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
                    #Imprimir datos:
                    mean, var, skew, kurt = geometrica.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                prob = geometrica.cdf(limite - 2)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = geometrica.sf(limite - 2) + geometrica.pmf(limite - 2)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = float(limite)
                                fp2 = geometrica.pmf(x2 - 2)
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
                    # Imprimir datos:
                    mean, var, skew, kurt = bernoulli.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                    # Imprimir datos:
                    mean, var, skew, kurt = nbinomial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                prob = nbinomial.cdf(limite + 1)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = nbinomial.sf(limite + 1) + nbinomial.pmf(limite + 1)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = limite + 1
                                fp2 = nbinomial.pmf(x2)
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
                    # Imprimir datos:
                    mean, var, skew, kurt = nbinomial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                prob = nbinomial.cdf(limite - k)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X≥x)':
                                prob = nbinomial.sf(limite - k) + nbinomial.pmf(limite - k)
                                self.dato5.setText(str(round(prob, 8)))
                            elif typeProbability == 'P(X=x)':
                                x2 = limite - k
                                fp2 = nbinomial.pmf(x2)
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
                    # Imprimir datos:
                    mean, var, skew, kurt = hipergeometrica.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                            prob = hipergeometrica.cdf(limite)
                            self.dato5.setText(str(round(prob, 8)))
                        elif typeProbability == 'P(X≥x)':
                            prob = hipergeometrica.sf(limite) + hipergeometrica.pmf(limite)
                            self.dato5.setText(str(round(prob, 8)))
                        elif typeProbability == 'P(X=x)':
                            x2 = limite
                            fp2 = hipergeometrica.pmf(x2)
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
                    # Imprimir datos:
                    mean, var, skew, kurt = normal.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                    self.dato4.setText(str(normal.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    self.dato4.setText(str(normal.ppf(1 - limite)))
                                elif typeProbability == '2P(X>|x|)':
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
                                    self.dato5.setText(str(normal.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    self.dato5.setText(str(1 - normal.cdf(limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    value = normal.cdf(limite)
                                    if value < 0.5:
                                        self.dato5.setText(str(2*value))
                                    else:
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
                    # Imprimir datos:
                    mean, var, skew, kurt = logNormal.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                    self.dato4.setText(str(logNormal.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                                    self.dato5.setText(str(logNormal.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                    # Imprimir datos:
                    mean, var, skew, kurt = exponencial.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                    self.dato4.setText(str(exponencial.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                                    self.dato5.setText(str(exponencial.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                    # Imprimir datos:
                    mean, var, skew, kurt = gamma.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                    self.dato4.setText(str(gamma.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                                    self.dato5.setText(str(gamma.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                                    self.dato4.setText(str(chiC.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                                    self.dato5.setText(str(chiC.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                    # Imprimir datos:
                    mean, var, skew, kurt = t.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                    self.dato4.setText(str(t.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    self.dato4.setText(str(t.ppf(1 - limite)))
                                elif typeProbability == '2P(X>|x|)':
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
                                    self.dato5.setText(str(t.cdf(limite)))
                                elif typeProbability == 'P(X>x)':
                                    self.dato5.setText(str(1 - t.cdf(limite)))
                                elif typeProbability == '2P(X>|x|)':
                                    value = t.cdf(limite)
                                    if value < 0.5:
                                        self.dato5.setText(str(2*value))
                                    else:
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
                     # Imprimir datos:
                    mean, var, skew, kurt = f.stats(moments='mvsk')
                    b = self.printMoments(mean, var, skew, kurt)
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
                                    self.dato4.setText(str(f.ppf(limite)))
                                elif typeProbability == 'P(X>x)':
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
                                    self.dato5.setText(str(1 - f.cdf(limite)))


app = QApplication([])
window = CalculadoraEstadistica()
window.show()
app.exec_()
