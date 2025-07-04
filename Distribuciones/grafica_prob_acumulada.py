from mplwidget import MplWidget
import numpy as np

class GraficaDeProbAcumulada(MplWidget):

    def __init__(self, parent = None):
        MplWidget.__init__(self, parent)

    def plotProbContinueFunction(self, dominio, rango, eje, nombre):
        # Grafíca de la Función de probabilidad acumulada
        self.canvas.axes.clear()
        self.canvas.axes.plot(dominio, rango)
        self.canvas.axes.axhline(1, color='r', linestyle='--')
        self.canvas.axes.set_title('Distribución ' + nombre + ' Acumulada')
        self.canvas.axes.set_ylabel('F(X \u2264 x)')
        self.canvas.axes.set_xlabel('x')
        self.canvas.axes.axis(eje)
        self.canvas.axes.grid(True)
        self.canvas.draw()

    def graficarFuncionDiscAcumulada(self, distribucion):
        # Inicialización de variables 
        dominio = distribucion.dominio
        rango = distribucion.cdf
        eje = distribucion.eje_cdf
        nombre = distribucion.nombre
        # Grafíca de la Función de probabilidad acumulada
        self.canvas.axes.clear()
        self.canvas.axes.vlines(dominio, 0, rango, colors='#2397d5', linestyle='--',lw=2, alpha=0.5)
        for i in range(len(dominio) - 1):
            self.canvas.axes.hlines(rango[i], dominio[i], dominio[i+1], colors='b',lw=2, alpha=0.5)
        self.canvas.axes.hlines(0, np.amin(dominio) - 100, np.amin(dominio), color='b', linestyle='-', lw=2, alpha=0.5)
        self.canvas.axes.hlines(1, np.amax(dominio), np.amax(dominio) + 100, color='b', linestyle='-', lw=2, alpha=0.5)
        self.canvas.axes.plot(dominio, rango, 'bo')
        self.canvas.axes.set_title('Distribución ' + nombre + ' Acumulada')
        self.canvas.axes.set_ylabel('P(X \u2264 x)')
        self.canvas.axes.set_xlabel('x')
        self.canvas.axes.axis(eje)
        self.canvas.axes.grid(True)
        self.canvas.draw()

    def plotProbabilidad(self, punto, leyenda):
        self.canvas.axes.plot(punto[0], punto[1], 'go', label=str(leyenda) + '$_{calc}$')
        self.canvas.axes.axhline(punto[1], color='green', linestyle='--', lw=2, alpha=0.5)
        self.canvas.draw()

    def plotRegionDiscrete(self, dominio, rango, probabilidad):
        self.canvas.axes.axhline(probabilidad, color='#d81c44', linestyle='--', lw=2, alpha=0.5)
        self.canvas.axes.hlines(0, np.amin(dominio) - 100, np.amin(dominio), color='b', linestyle='-', lw=2, alpha=0.5)
        self.canvas.axes.vlines(dominio, 0, rango, colors='#d81c44', linestyle='--',lw=2, alpha=0.5)
        self.canvas.axes.plot(dominio, rango, 'ro')
        if len(dominio) > 1:
            for i in range(len(dominio) - 1):
                self.canvas.axes.hlines(rango[i], dominio[i], dominio[i+1], colors='#f00732',lw=2, alpha=0.5)
                self.canvas.draw()
        else:
            self.canvas.draw()

    def plotRegionDiscrete1(self, prob):
        self.canvas.axes.axhline(prob, color='#d81c44', linestyle='--', lw=2, alpha=0.5)
        self.canvas.draw()
