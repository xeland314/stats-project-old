from mplwidget import MplWidget
import numpy as np

class GraficaDeProbabilidad(MplWidget):

    def __init__(self, parent = None):
        MplWidget.__init__(self, parent)

    def plotProbContinueFunction(self, dominio, rango, eje, nombre):
        # Gráfica de la Función de Masa de Probabilidad
        self.canvas.axes.clear()
        self.canvas.axes.plot(dominio, rango)
        self.canvas.axes.set_title('Distribución ' + nombre)
        self.canvas.axes.set_ylabel('p(x)')
        self.canvas.axes.set_xlabel('x')
        self.canvas.axes.axis(eje)
        self.canvas.axes.grid(True)
        self.canvas.draw()

    def graficarFuncionDiscreta(self, distribucion):
        # Inicialización de variables 
        dominio = distribucion.dominio
        rango = distribucion.fmp
        eje = distribucion.eje_fmp
        nombre = distribucion.nombre
        # Gráfica de la Función de Masa de Probabilidad
        self.canvas.axes.clear()
        self.canvas.axes.vlines(dominio, 0, rango, colors='#2397d5', linestyle='--', lw=2, alpha=0.5)
        for i in range(len(dominio) - 1):
            self.canvas.axes.hlines(0, dominio[i] + 0.025, dominio[i+1] - 0.025, colors='b',lw=2, alpha=0.5)
        self.canvas.axes.hlines(0, np.amin(dominio) - 100, np.amin(dominio), color='b', linestyle='-', lw=2, alpha=0.5)
        self.canvas.axes.hlines(0, np.amax(dominio), np.amax(dominio) + 100, color='b', linestyle='-', lw=2, alpha=0.5)
        self.canvas.axes.plot(dominio, rango, 'bo')
        self.canvas.axes.set_title('Distribución ' + nombre)
        self.canvas.axes.set_ylabel('P(X = x)')
        self.canvas.axes.set_xlabel('x')
        self.canvas.axes.axis(eje)
        self.canvas.axes.grid(True)
        self.canvas.draw()

    def plotRegion(self, dominio, rango, punto):
        self.canvas.axes.fill_between(dominio, rango, facecolor='#2397d5')
        self.canvas.axes.plot(punto[0], punto[1], 'go', label='$X_{obs}$')
        self.canvas.draw()

    def plotRegionDiscrete(self, dominio, rango):
        self.canvas.axes.vlines(dominio, 0, rango, colors='#d81c44', linestyle='--',lw=2, alpha=0.5)
        self.canvas.axes.plot(dominio, rango, 'ro')
        self.canvas.draw()