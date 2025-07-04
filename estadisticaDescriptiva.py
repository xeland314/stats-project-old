import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tabulate import tabulate

def eliminarDuplicados(array):
    array = np.sort(array)
    tempArray = []
    for i in range(0, len(array) - 1, 1):
        pivote = array[i]
        if pivote != array[i + 1]:
            tempArray.append(pivote)
    tempArray.append(array[len(array)-1])
    return tempArray

def contarElementosRepetidos(array):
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

def freqAcumulada(frecuencias):
    freqAcum = []
    sumatoria = 0
    for i in range(0, len(frecuencias), 1):
        sumatoria += frecuencias[i]
        freqAcum.append(sumatoria)
    return freqAcum

def freqRelativa(frecuencias, total):
    freqRel = []
    for i in range(0, len(frecuencias), 1):
        freqRel.append(frecuencias[i] / total)
    return freqRel

def printLine():
    print('---------------------------------------------')

def cuartiles(data):
    # ------- Cuartiles --------
    q1 = np.percentile(data, 25)
    q2 = np.percentile(data, 50)
    q3 = np.percentile(data, 75)
    valorMin = np.amin(data)
    valorMax = np.amax(data)
    # Acomodar reultados con sus etiquetas:
    namesQ = ["Valor mínimo:", "Q1:", "Mediana:", "Q3:", "Valor máximo:"]
    cuartiles = [valorMin, q1, q2, q3, valorMax]
    quartiles = {'Cuartiles': namesQ, 'Resultados': cuartiles}
    quartiles = pd.DataFrame(quartiles)
    return quartiles

def deciles(data):
    # -------- Deciles ---------
    d1 = np.percentile(data, 10)
    d2 = np.percentile(data, 20)
    d3 = np.percentile(data, 30)
    d4 = np.percentile(data, 40)
    d5 = np.percentile(data, 50)
    d6 = np.percentile(data, 60)
    d7 = np.percentile(data, 70)
    d8 = np.percentile(data, 80)
    d9 = np.percentile(data, 90)
    valorMin = np.amin(data)
    valorMax = np.amax(data)
    # Acomodar reultados con sus etiquetas:
    namesD = ["D0:", "D1:", "D2: ", "D3: ", "D4: ", "D5: ",
              "D6:", "D7: ", "D8: ", "D9: ", "D10:"]
    deciles1 = [valorMin, d1, d2, d3, d4, d5, d6, d7, d8, d9, valorMax]
    deciles = {'Deciles': namesD, 'Resultados': deciles1}
    deciles = pd.DataFrame(deciles)
    return deciles

def infoBasica(data):
    # ------ Datos básicos -----
    muestra = len(data)
    valorMin = np.amin(data)
    valorMax = np.amax(data)
    rango = np.ptp(data)
    media = np.mean(data)
    varianza = np.var(data)
    sd = np.std(data)
    # Acomodar reultados con sus etiquetas:
    info = ["Tamaño:", "Mínimo:", "Máximo:", "Rango:", "Media:", "Varianza:", "Desviación estándar:"]
    resultados = [muestra, valorMin, valorMax, rango, media, varianza, sd]
    basicInfo = {'Información': info, 'Resultados': resultados}
    basicInfo = pd.DataFrame(basicInfo)
    return basicInfo

def freqTable(data):
    # --- Tabla de Frecuencias ---
    muestra = len(data)
    x = eliminarDuplicados(data)
    freq = contarElementosRepetidos(data)
    freqAcum = freqAcumulada(freq)
    freqRel = freqRelativa(freq, muestra)
    freqRelAcum = freqAcumulada(freqRel)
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

def describirDatosEstadisticos(data):
    basicInfo = infoBasica(data)
    quartiles = cuartiles(data)
    decil = deciles(data)
    tablaFreq = freqTable(data)
    # Impresión de datos:
    print(tabulate(basicInfo, headers='keys', tablefmt='psql'))
    printLine()
    print(tabulate(quartiles, headers='keys', tablefmt='psql'))
    printLine()
    print(tabulate(decil, headers='keys', tablefmt='psql'))
    printLine()
    dataSorted = np.sort(data)
    print('------------- Datos ordenados ---------------')
    print(dataSorted)
    printLine()
    print('     ---------- Tabla de Frecuencias ----------     ')
    print(tabulate(tablaFreq, headers='keys', tablefmt='psql'))

def plotBoxplot(data, ax=None):
    ax.grid(True)
    ax.boxplot(data, 0, None, 0)
    ax.set_title('Diagrama de caja y bigote')
    q1 = np.percentile(data, 25)
    q2 = np.percentile(data, 50)
    q3 = np.percentile(data, 75)
    ax.text(q1, 1.15, r"$Q_{1} = $" + str(q1),
            ha='center', va='center',
            size=10, wrap=False)
    ax.text(q2, 1.15, r"$Me = $" + str(q2),
            ha='center', va='center',
            size=10, wrap=False)
    ax.text(q3, 1.15, r"$Q_{3} = $" + str(q3),
            ha='center', va='center',
            size=10, wrap=False)
    ax.set_xlabel('x')
    return ax

def plotHistog(x, y, ax=None):
    ax.hist(x, y, edgecolor='black')
    ax.set_title('Histograma')
    ax.set_ylabel('Frecuencias')
    ax.set_xlabel('x')
    ax.grid(False)
    return ax

def plotBars(x, y, ax=None):
    ax.grid(True)
    rects = ax.bar(x, y, edgecolor='black')
    ax.bar_label(rects, padding=3)
    ax.set_title('Diagrama de barras')
    ax.set_ylabel('Frecuencias')
    ax.set_xlabel('x')
    return ax

def plotPie(x, y, ax=None):
    ax.pie(x, labels = y, autopct='%1.1f%%')
    ax.set_title('Diagrama de sectores')
    ax.axis('equal')
    return ax

def plotScatter(x, y, ax=None):
    ax.grid(True)

    def addSecondAxis(ax):
        ax2.set_ylim(0, 1)
        ax2.figure.canvas.draw()
    
    ax2 = ax.twinx()
    ax.callbacks.connect("ylim_changed", addSecondAxis)
    ax2.plot(x, y, color='black', linestyle='--')
    ax.set_title('Diagrama de barras')
    return(ax)
    
data = [49, 56, 53, 41, 49, 59, 56, 59, 57, 43, 47, 53, 47,
        48, 43, 49, 47, 56, 48, 43, 44, 41, 49, 42, 49, 43,
        56, 49, 47, 55, 41, 44, 55, 49, 59, 56, 49, 57, 41,
        47, 48, 41, 47, 43, 56, 44, 53, 47, 43, 47, 43, 59,
        53, 43, 47, 49, 42, 47, 49, 42, 57, 55, 44, 42, 49,
        59, 56, 48, 59, 59, 57, 42, 41, 47, 48, 44, 56, 53,
        53, 47, 56, 56, 48, 41, 56, 55, 56, 42, 59, 57]

describirDatosEstadisticos(data)
##table = freqTable(data)
##x = table['x']
##fi = table['fi']
##fr = table['fr']
##x = x.to_numpy()
##fi = fi.to_numpy()
##fr = fr.to_numpy()
##fig, ax = plt.subplots(2, 2, figsize=(8,8))
##
##plotCaja = plotBoxplot(data, ax[0, 0])
##plotHistograma = plotHistog(data, x, ax[0, 1])
##plotBarras = plotBars(x, fi, ax[1, 0])
##plotPoligono = plotScatter(x, fr, ax[1, 0])
##plotSectors = plotPie(fi, x, ax[1, 1])
##plt.show()



"""
Determine:
a) El número de días en los que se utilizaron, en cada uno de ellos, menos de 48 galones de
gasolina. Respuesta(s): 38 días.
b) El número de días en los que se utilizaron mínimo 45 galones y menos de 56 galones.
Respuesta(s): 39 días.
c) El número total de galones de gasolina que se utilizaron en los 32 días de mayor consumo.
Respuesta(s): 1808 galones.
d) El número total de galones de gasolina que se utilizaron en los 25 días de menor consumo.
Respuesta(s): 1059 galones
"""


##datos1 = freqTable(data)
##pregunta1 = datos1.loc[datos1['x']<48]
##respuesta1 = pregunta1['fi'].sum()
##pregunta2 = datos1.loc[(datos1['x']>45) & (datos1['x']<56)]
##respuesta2 = pregunta2['fi'].sum()
##pregunta3 = datos1.loc[datos1['Fi']>90-32]
##respuesta3 = pregunta3['xifi'].sum()
##pregunta4 = datos1.loc[datos1['Fi']<25]
##respuesta4 = pregunta4['xifi'].sum()
##
##print('------------ Pregunta 1 ------------')
##print(tabulate(pregunta1, headers='keys', tablefmt='psql'))
##print('Respuesta 1: ', respuesta1)
##print('------------ Pregunta 2 ------------')
##print(tabulate(pregunta2, headers='keys', tablefmt='psql'))
##print('Respuesta 2: ', respuesta2)
##print('------------ Pregunta 3 ------------')
##print(tabulate(pregunta3, headers='keys', tablefmt='psql'))
##print('Respuesta 3: ', respuesta3)
##print('------------ Pregunta 4 ------------')
##print(tabulate(pregunta4, headers='keys', tablefmt='psql'))
##print('Respuesta 4: ', respuesta4)







