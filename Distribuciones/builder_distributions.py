from distribuciones import (
    Bernoulli,
    BinomialNegativaI,
    BinomialNegativaII,
    ChiCuadrado,
    Distribucion,
    Binomial,
    Exponencial,
    FDist,
    Gamma,
    GeometricaI,
    GeometricaII,
    LogNormal,
    Normal,
    Poisson,
    tStudent
)

class CreadorDeDistribuciones(object):

    def __init__(self) -> None:
        self.__reset()

    def __reset(self) -> None:
        self._distribucion = None

    def crear_distribucion(self, nombre, parametros = ()) -> None:
        if(nombre == "Binomial"):
            self.__crear_binomial_dist(parametros)
        elif(nombre == "Poisson"):
            self.__crear_poisson_dist(parametros)
        elif(nombre == "Geométrica I"):
            self.__crear_geo1_dist(parametros)
        elif(nombre == "Geométrica II"):
            self.__crear_geo2_dist(parametros)
        elif(nombre == "Bernoulli"):
            self.__crear_bernoulli_dist(parametros)
        elif(nombre == "Binomial Negativa I"):
            self.__crear_binneg1_dist(parametros)
        elif(nombre == "Binomial Negativa II"):
            self.__crear_binneg2_dist(parametros)
        elif(nombre == "Normal"):
            self.__crear_normal_dist(parametros)
        elif(nombre == "Log Normal"):
            self.__crear_lognormal_dist(parametros)
        elif(nombre == "Chi cuadrado"):
            self.__crear_chi2_dist(parametros)
        elif(nombre == "Exponencial"):
            self.__crear_exponencial_dist(parametros)
        elif(nombre == "Gamma"):
            self.__crear_gamma_dist(parametros)
        elif(nombre == "t-Student"):
            self.__crear_tstudent_dist(parametros)
        elif(nombre == "F"):
            self.__crear_fdist_dist(parametros)

    @property
    def distribucion(self) -> Distribucion:
        dist = self._distribucion
        self.__reset()
        return dist

    def __crear_binomial_dist(self, parametros = ()):
        self._distribucion = Binomial(parametros)

    def __crear_poisson_dist(self, parametros = ()):
        self._distribucion = Poisson(parametros)

    def __crear_geo1_dist(self, parametros = ()):
        self._distribucion = GeometricaI(parametros)

    def __crear_geo2_dist(self, parametros = ()):
        self._distribucion = GeometricaII(parametros)

    def __crear_bernoulli_dist(self, parametros = ()):
        self._distribucion = Bernoulli(parametros)

    def __crear_binneg1_dist(self, parametros = ()):
        self._distribucion = BinomialNegativaI(parametros)

    def __crear_binneg2_dist(self, parametros = ()):
        self._distribucion = BinomialNegativaII(parametros)

    def __crear_normal_dist(self, parametros = ()):
        self._distribucion = Normal(parametros)

    def __crear_lognormal_dist(self, parametros = ()):
        self._distribucion = LogNormal(parametros)

    def __crear_exponencial_dist(self, parametros = ()):
        self._distribucion = Exponencial(parametros)

    def __crear_gamma_dist(self, parametros = ()):
        self._distribucion = Gamma(parametros)

    def __crear_chi2_dist(self, parametros = ()):
        self._distribucion = ChiCuadrado(parametros)

    def __crear_tstudent_dist(self, parametros = ()):
        self._distribucion = tStudent(parametros)

    def __crear_fdist_dist(self, parametros = ()):
        self._distribucion = FDist(parametros)