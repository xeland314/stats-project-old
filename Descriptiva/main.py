from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox
)
from PyQt5.uic import loadUi

import numpy as np 
import pandas as pd 
import re 

import sys
from os import environ
environ["QT_FONT_DPI"] = "96"

class AnalizadorDatosDiscretos(object):
    data =  49, 56, 53, 41, 49, 59, 56, 59, 57, 43, 47, 53, 47,48, 43, 49, 47, 56, 48, 43, 44, 41, 49, 42, 49, 43, 56, 49, 47, 55, 41, 44, 55, 49, 59, 56, 49, 57, 41, 47, 48, 41, 47, 43, 56, 44, 53, 47, 43, 47, 43, 59, 53, 43, 47, 49, 42, 47, 49, 42, 57, 55, 44, 42, 49, 59, 56, 48, 59, 59, 57, 42, 41, 47, 48, 44, 56, 53, 53, 47, 56, 56, 48, 41, 56, 55, 56, 42, 59, 57
    def __init__(self, data):
        self.datosNoProcesados = data
        self.datosProcesados = re.findall(r"[\w']+", data)
        print(self.datosProcesados)
        self.tablaDeFrecuencias = self.freqTable(self.datosProcesados)
    
    @property
    def tablaDeFrecuencias(self):
        return tablaDeFrecuencias

    def eliminarDuplicados(self, array):
        array = np.sort(array)
        tempArray = []
        for i in range(0, len(array) - 1, 1):
            pivote = array[i]
            if pivote != array[i + 1]:
                tempArray.append(pivote)
        tempArray.append(array[len(array)-1])
        return tempArray

    def contarElementosRepetidos(self, array):
        array = np.sort(array)
        tempArray = []
        counter = 0
        aux = array[0]
        for i in range(0, len(array), 1):
            if aux == array[i]:
                counter += 1
            else:
                tempArray.append(counter)
                counter = 1
                aux = array[i]
        tempArray.append(counter)
        return tempArray

    def freqAcumulada(self, frecuencias):
        freqAcum = []
        sumatoria = 0
        for i in range(0, len(frecuencias), 1):
            sumatoria += frecuencias[i]
            freqAcum.append(sumatoria)
        return freqAcum

    def freqRelativa(self, frecuencias, total):
        freqRel = []
        for i in range(0, len(frecuencias), 1):
            freqRel.append(frecuencias[i] / total)
        return freqRel

    def procesar_data(self, first_data):
        result = []
        for item in first_data:
            result.append(float(item))
        return result 

    def freqTable(self, data):
        # --- Tabla de Frecuencias ---
        data = self.procesar_data(data)
        muestra = len(data)
        x = self.eliminarDuplicados(data)
        freq = self.contarElementosRepetidos(data)
        freqAcum = self.freqAcumulada(freq)
        freqRel = self.freqRelativa(freq, muestra)
        freqRelAcum = self.freqAcumulada(freqRel)
        xFreq = []
        for i in range(0, len(x), 1):
            num = x[i] * freq[i]
            xFreq.append(num)
            num = 0
        # Acomodar reultados con sus etiquetas:
        tablaFreq = {'x': x,
                    'fi': freq,
                    'xifi': xFreq,
                    'Fi': freqAcum,
                    'fr': freqRel,
                    'Fri': freqRelAcum}
        tablaFreq = pd.DataFrame(tablaFreq)
        return tablaFreq

class AppEstadistica(QMainWindow):

    def __init__(self):
        QMainWindow.__init__(self)
        loadUi("graphics.ui", self)
        self.setWindowTitle("AppEstadistica")
        self.analizar_dicrete_data_btn.clicked.connect(self.__analizar_datos_discretos)

    def __analizar_datos_discretos(self):
        datos = AnalizadorDatosDiscretos(self.data.toPlainText()).tablaDeFrecuencias()
        self.__fill_table(data, self.tabla_freq_discreta)

    # --------------- Llenando la tabla ------------------
    # ----------- QTableWidget : No QTableView -----------
    def __fill_table(self, data, table):
        header = table.horizontalHeader()
        vHeader = table.verticalHeader()
        table.setRowCount(0)
        for row, form in enumerate(data):
            table.insertRow(row)
            for column, item in enumerate(form):
                table.setItem(row, column, QTableWidgetItem(str(item)))
                header.setSectionResizeMode(column, QHeaderView.ResizeToContents)
            vHeader.setSectionResizeMode(row, QHeaderView.ResizeToContents)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    #app.setWindowIcon(QIcon("icono.ico"))
    app.setStyle('Fusion')
    window = AppEstadistica()
    window.show()
    sys.exit(app.exec_())


