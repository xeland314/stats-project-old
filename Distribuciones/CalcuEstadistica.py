from builder_distributions import CreadorDeDistribuciones

from PyQt5.QtWidgets import (
    QHeaderView,
    QMainWindow,
    QTableWidgetItem
)

from PyQt5.uic import loadUi

class CalcuEstadistica(QMainWindow):

    def __init__(self):
        QMainWindow.__init__(self)
        loadUi("gui.ui", self)
        self.setWindowTitle("Calculadora Estadística")
        self.constructor_dist = CreadorDeDistribuciones()
        self.distribuciones.currentTextChanged.connect(self.__cambiar_opciones)
        self.distribuciones.currentTextChanged.connect(self.__set_etiquetas)
        self.btn_graficar.clicked.connect(self.__graficar_distribucion)

    def __mostrar_momentos(self, momentos):
        self.momentos_text.setText(
            "Media:\t" + str(momentos[0]) + "\n" +
            "Varianza:\t" + str(momentos[1]) + "\n" +
            "Asimetría:\t" + str(momentos[2]) + "\n" +
            "Curtosis:\t" + str(momentos[3] + 3)
        )

    def __mostrar_tabla_de_resultados(self, dominio, fmp, cdf):
        self.dataTable.setRowCount(len(dominio))
        header = self.dataTable.horizontalHeader()
        vHeader = self.dataTable.verticalHeader()
        for i in range(len(dominio)):
            for j in range(3):
                if j == 0:
                    self.dataTable.setItem(i, j, QTableWidgetItem(str(round(dominio[i], 6))))
                elif j == 1:
                    self.dataTable.setItem(i, j, QTableWidgetItem(str(round(fmp[i], 6))))
                elif j == 2:
                    self.dataTable.setItem(i, j, QTableWidgetItem(str(round(cdf[i], 6))))
                header.setSectionResizeMode(j, QHeaderView.ResizeToContents)
            vHeader.setSectionResizeMode(i, QHeaderView.ResizeToContents)

    def __graficar_distribucion(self):
        eleccion = self.distribuciones.currentText()
        parametros = (self.dato1.value(), self.dato2.value(), self.dato3.value())
        
        if(eleccion == "Ninguna"):
            pass

        opciones = [
            "Binomial","Poisson", 
            "Geométrica I","Geométrica II",
            "Bernoulli",
            "Binomial Negativa I","Binomial Negativa II",
            "Normal", "Log Normal",
            "Chi cuadrado", "Exponencial",
            "Gamma", "t-Student", "F"
        ]

        for opcion in opciones:
            if(opcion == eleccion):
                self.constructor_dist.crear_distribucion(opcion, parametros)
                self.distribucion = self.constructor_dist.distribucion
        
        try:
            self.grafica_de_prob.graficarFuncionDiscreta(self.distribucion)
            self.grafica_de_prob_acum.graficarFuncionDiscAcumulada(self.distribucion)
            self.__mostrar_momentos(self.distribucion.momentos)
            self.__mostrar_tabla_de_resultados(
                self.distribucion.dominio,
                self.distribucion.fmp,
                self.distribucion.cdf
            )
        except Exception:
            return

    def __cambiar_opciones(self):
        opcion = self.distribuciones.currentText()
        if(opcion == "Ninguna"):
            self.dato1.hide()
            self.dato2.hide()
            self.dato3.hide()
        elif(
            opcion == "Poisson" or
            opcion == "Geométrica I" or
            opcion == "Geométrica II" or
            opcion == "Bernoulli" or
            opcion == "Exponencial" or 
            opcion == "Chi cuadrado" or 
            opcion == "t-Student"
        ):
            self.dato1.show(); self.dato1.setValue(0)
            self.dato2.hide()
            self.dato3.hide()
        elif(
            opcion == "Binomial" or
            opcion == "Binomial Negativa I" or 
            opcion == "Binomial Negativa II" or
            opcion == "Normal" or
            opcion == "Log Normal" or 
            opcion == "Gamma" or
            opcion == "F"
        ):
            self.dato1.show(); self.dato1.setValue(0)
            self.dato2.show(); self.dato2.setValue(0)
            self.dato3.hide()
        elif(opcion == "Hipergeométrica"):
            self.dato1.show(); self.dato1.setValue(0)
            self.dato2.show(); self.dato2.setValue(0)
            self.dato3.show(); self.dato3.setValue(0)

    def __set_etiquetas(self):
        opcion = self.distribuciones.currentText()
        if(opcion == "Ninguna"):
            self.etiqueta1.clear()
            self.etiqueta2.clear()
            self.etiqueta3.clear()
        elif(opcion == "Binomial"):
            self.etiqueta1.setText("n: ")
            self.etiqueta2.setText("p: ")
            self.etiqueta3.clear()
        elif(opcion == "Poisson"):
            self.etiqueta1.setText("\u03BB: ")
            self.etiqueta2.clear()
            self.etiqueta3.clear()
        elif(
            opcion == "Bernoulli" or 
            opcion == "Geométrica I" or 
            opcion == "Geométrica II"
        ):
            self.etiqueta1.setText("p: ")
            self.etiqueta2.clear()
            self.etiqueta3.clear()
        elif(
            opcion == "Binomial Negativa I" or
            opcion == "Binomial Negativa II"
        ):
            self.etiqueta1.setText("k: ")
            self.etiqueta2.setText("p: ")
            self.etiqueta3.clear()
        elif(opcion == "Hipergeométrica"):
            self.etiqueta1.setText("a: ")
            self.etiqueta2.setText("n: ")
            self.etiqueta3.setText("N: ")
        elif(
            opcion == "Normal" or
            opcion == "Log Normal"
        ):
            self.etiqueta1.setText("\u03BC: ")
            self.etiqueta2.setText("\u03C3: ")
            self.etiqueta3.clear()
        elif(opcion == "Exponencial"):
            self.etiqueta1.setText("\u03bb: ")
            self.etiqueta2.clear()
            self.etiqueta3.clear()
        elif(
            opcion == "Gamma" or
            opcion == "F"
        ):
            self.etiqueta1.setText("\u03B1: ")
            self.etiqueta2.setText("\u03B2: ")
            self.etiqueta3.clear()
        elif(
            opcion == "Chi cuadrado" or 
            opcion == "t-Student"
        ):
            self.etiqueta1.setText("v: ")
            self.etiqueta2.clear()
            self.etiqueta3.clear()
