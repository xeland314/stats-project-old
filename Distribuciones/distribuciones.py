from abc import ABCMeta, abstractmethod
from scipy import stats

from numpy import(
    arange, 
    linspace,
    amin,
    amax
)

class Distribucion(metaclass = ABCMeta):

    __distribucion = None
    __dominio = None
    __eje_fmp = None
    __eje_cdf = None
    __fmp = None
    __cdf = None
    __mean = None
    __var = None
    __skew = None
    __kurt = None

    def __init__(self, parametros, nombre):
        self.__parametros = parametros 
        self.__nombre = nombre

    @abstractmethod
    def _calcular_dominio_rango(self):
        pass

    @abstractmethod
    def _calcular_fmp_cdf(self):
        pass

    def _calcular_momentos(self):
        self.momentos = self.distribucion.stats(moments='mvsk')


    # ------ Getters ------ #
    @property
    def distribucion(self):
        return self.__distribucion

    @property 
    def nombre(self):
        return self.__nombre

    @property
    def parametros(self):
        return self.__parametros

    @property 
    def eje_fmp(self):
        return self.__eje_fmp
    
    @property
    def eje_cdf(self):
        return self.__eje_cdf

    @property
    def fmp(self):
        return self.__fmp

    @property
    def cdf(self):
        return self.__cdf

    @property
    def momentos(self):
        return (self.__mean, self.__var, self.__skew, self.__kurt)

    @property
    def dominio(self):
        return self.__dominio

    # ----- Setters ----- #

    @distribucion.setter
    def distribucion(self, dist):
        self.__distribucion = dist 

    @fmp.setter
    def fmp(self, fmp):
        self.__fmp = fmp

    @cdf.setter
    def cdf(self, cdf):
        self.__cdf = cdf

    @eje_fmp.setter
    def eje_fmp(self, dominio):
        self.__eje_fmp = dominio

    @eje_cdf.setter
    def eje_cdf(self, rango):
        self.__eje_cdf = rango

    @dominio.setter
    def dominio(self, x):
        self.__dominio = x

    @momentos.setter
    def momentos(self, momentos = ()):
        self.__mean = momentos[0]
        self.__var = momentos[1]
        self.__skew = momentos[2]
        self.__kurt = momentos[3]
    
    # --------------------------------- #

class Binomial(Distribucion):

    def __init__(self, parametros = (), nombre = "Binomial"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.binom(
            self.parametros[0],
            self.parametros[1]
        )
        self.dominio = arange(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(1) + 1
        )
        self.fmp = self.distribucion.pmf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0, 
            amax(self.fmp) + 0.05
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.25,
            0,
            1.025
        ]

class Poisson(Distribucion):

    def __init__(self, parametros = (), nombre = "Poisson"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.poisson(self.parametros[0])
        self.dominio = arange(
            self.distribucion.ppf(0.0000001),
            self.distribucion.ppf(0.999999)
        )
        self.fmp = self.distribucion.pmf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.25,
            0,
            amax(self.fmp) + 0.05
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.25,
            0,
            1.025
        ]

class GeometricaI(Distribucion):

    def __init__(self, parametros = (), nombre = "Geométrica I"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.geom(self.parametros[0], 1)
        self.dominio = arange(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999)
        )
        self.fmp = self.distribucion.pmf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)
        self.dominio -= 2

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.30,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.05
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.30,
            amax(self.dominio) + 0.25,
            0,
            1.025
        ]

class GeometricaII(Distribucion):

    def __init__(self, parametros = (), nombre = "Geométrica II"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.geom(self.parametros[0])
        self.dominio = arange(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999)
        )
        self.fmp = self.distribucion.pmf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.30,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.05
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.30,
            amax(self.dominio) + 0.25,
            0,
            1.025
        ]

class Bernoulli(Distribucion):

    def __init__(self, parametros = (), nombre = "Bernoulli"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.bernoulli(self.parametros[0])
        self.dominio = arange(0,2)
        self.fmp = self.distribucion.pmf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 1.5,
            amax(self.dominio) + 1.5,
            0,
            amax(self.fmp) + 0.05
        ]
        self.eje_cdf = [
            amin(self.dominio) - 1.5,
            amax(self.dominio) + 1.5,
            0,
            1.025
        ]

class BinomialNegativaI(Distribucion):

    def __init__(self, parametros = (), nombre = "Binomial Negativa I"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.nbinom(
            self.parametros[0],
            self.parametros[1],
            1
        )
        self.dominio = arange(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999) + 1
        )
        self.fmp = self.distribucion.pmf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)
        self.dominio -= 1

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.10,
            0,
            amax(self.fmp) + 0.05
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.25,
            0,
            1.025
        ]

class BinomialNegativaII(Distribucion):

    def __init__(self, parametros = (), nombre = "Binomial Negativa I"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.nbinom(
            self.parametros[0], 
            self.parametros[1]
        )
        self.dominio = arange(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999) + 1
        )
        self.fmp = self.distribucion.pmf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)
        self.dominio += self.parametros[0]

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.25,
            0,
            amax(self.fmp) + 0.05
        ]
        self.eje_cdf = [
            amin(self.dominio) - 1,
            amax(self.dominio) + 0.25,
            0,
            1.025
        ]

class Normal(Distribucion):

    def __init__(self, parametros = (), nombre = "Normal"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.norm(
            self.parametros[0], 
            self.parametros[1]
        )
        self.dominio = linspace(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999), 100
        )
        self.fmp = self.distribucion.pdf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.005
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0,
            1.025
        ]

class LogNormal(Distribucion):

    def __init__(self, parametros = (), nombre = "Log-Normal"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.lognorm(
            self.parametros[0], 
            self.parametros[1]
        )
        self.dominio = linspace(
            self.distribucion.ppf(0),
            self.distribucion.ppf(0.9999), 100
        )
        self.fmp = self.distribucion.pdf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.005
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0,
            1.025
        ]

class Exponencial(Distribucion):

    def __init__(self, parametros = (), nombre = "Exponencial"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.expon(
            scale = 1 /self.parametros[0]
        )
        self.dominio = linspace(
            self.distribucion.ppf(0),
            self.distribucion.ppf(0.9999), 100
        )
        self.fmp = self.distribucion.pdf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.005
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0,
            1.025
        ]

class Gamma(Distribucion):

    def __init__(self, parametros = (), nombre = "Gamma"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.gamma(
            self.parametros[0], 
            scale = 1 / self.parametros[1]
        )
        self.dominio = linspace(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999), 100
        )
        self.fmp = self.distribucion.pdf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.005
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0,
            1.025
        ]

class ChiCuadrado(Distribucion):

    def __init__(self, parametros = (), nombre = "Chi cuadrado"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.chi2(self.parametros[0])
        self.dominio = linspace(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999), 100
        )
        self.fmp = self.distribucion.pdf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.005
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0,
            1.025
        ]

class tStudent(Distribucion):

    def __init__(self, parametros = (), nombre = "t-Student"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.t(self.parametros[0])
        self.dominio = linspace(
            self.distribucion.ppf(0.00001),
            self.distribucion.ppf(0.99999), 100
        )
        self.fmp = self.distribucion.pdf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.005
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0,
            1.025
        ]

class FDist(Distribucion):

    def __init__(self, parametros = (), nombre = "F"):
        super().__init__(parametros, nombre)
        self._calcular_fmp_cdf()
        self._calcular_dominio_rango()
        self._calcular_momentos()

    def _calcular_fmp_cdf(self):
        self.distribucion = stats.f(
            self.parametros[0],
            self.parametros[1]
        )
        self.dominio = linspace(
            self.distribucion.ppf(0.0001),
            self.distribucion.ppf(0.9999), 250
        )
        self.fmp = self.distribucion.pdf(self.dominio)
        self.cdf = self.distribucion.cdf(self.dominio)

    def _calcular_dominio_rango(self):
        self.eje_fmp = [
            amin(self.dominio) - 0.25,
            amax(self.dominio) + 0.05,
            0,
            amax(self.fmp) + 0.005
        ]
        self.eje_cdf = [
            amin(self.dominio) - 0.025,
            amax(self.dominio) + 0.025,
            0,
            1.025
        ]