import matplotlib.pyplot as plt
import numpy as np 
from scipy import stats 
import seaborn as sns 
from math import factorial
import pandas as pd 

#Parámetros esteticos de seaborn
sns.set_palette("deep", desat=.6)
sns.set_context(rc={"figure.figsize": (12, 24)})

#Distribuciones Discretas:
def poissonDist(parametro):
    # Graficando Poisson
    name = "Poisson"
    mu =  parametro # parametro de forma 
    poisson = stats.poisson(mu) # Distribución
    x = np.arange(poisson.ppf(0.0000001), poisson.ppf(0.999999))
    fmp = poisson.pmf(x) # Función de Masa de Probabilidad
    Fp = poisson.cdf(x) # Función de probabilidad acumulada
    rango1 = [np.amin(x) - 0.25,
              np.amax(x) + 0.25, 0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.25,
             np.amax(x) + 0.25, 0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1

def binDist(n, p):
    # Graficando Binomial
    name = "Binomial"
    binomial = stats.binom(n, p) # Distribución
    x = np.arange(binomial.ppf(0), binomial.ppf(1) + 1)
    fmp = binomial.pmf(x) # Función de Masa de Probabilidad
    Fp = binomial.cdf(x)
    rango1 = [np.amin(x), np.amax(x),
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x), np.amax(x) + 0.25,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1

def binNeg2Dist(n, p):
    # Graficando Binomial
    name = "Binomial Negativa II"
    nbinomial = stats.nbinom(n, p) # Distribución
    x = np.arange(nbinomial.ppf(0.0001), nbinomial.ppf(0.9999) + 1)
    fmp = nbinomial.pmf(x) # Función de Masa de Probabilidad
    Fp = nbinomial.cdf(x)
    rango1 = [np.amin(x) - 0.05, np.amax(x),
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.05, np.amax(x) + 0.25,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1

def binNegDist(k, n, p):
    # Graficando Binomial
    name = "Binomial Negativa I"
    nbinomial = stats.nbinom(n, p, k) # Distribución
    x = np.arange(nbinomial.ppf(0.01), nbinomial.ppf(0.99))
    fmp = nbinomial.pmf(x) # Función de Masa de Probabilidad
    Fp = nbinomial.cdf(x)
    rango1 = [np.amin(x) - 0.05, np.amax(x),
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.05, np.amax(x) + 0.25,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1

def geometrica2Dist(p):
    # Graficando Binomial
    name = "Geométrica II"
    P =  p # parametro de forma 
    geometrica = stats.geom(P) # Distribución
    x = np.arange(geometrica.ppf(0.0001), geometrica.ppf(0.9999))
    fmp = geometrica.pmf(x) # Función de Masa de Probabilidad
    Fp = geometrica.cdf(x)
    rango1 = [np.amin(x) - 0.300, np.amax(x) + 0.050,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.300, np.amax(x) + 0.250,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1

def geometricaDist(p):
    # Graficando Grométrica
    name = "Geométrica I"
    geometrica = stats.geom(p, 1) # Distribución
    x = np.arange(geometrica.ppf(0.0001), geometrica.ppf(0.9999))
    fmp = geometrica.pmf(x) # Función de Masa de Probabilidad
    Fp = geometrica.cdf(x)
    rango1 = [np.amin(x) - 0.300, np.amax(x) + 0.050,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.300, np.amax(x) + 0.250,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1

def hiperGeoDist(M, n, N):
    # Graficando Binomial
    name = "Hipergeométrica"
    hipergeometrica = stats.hypergeom(M, n, N) # Distribución
    x = np.arange(0, n+1)
    fmp = hipergeometrica.pmf(x) # Función de Masa de Probabilidad
    Fp = hipergeometrica.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.25,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x)': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1

def bernoulliDist(p):
    # Graficando Binomial
    name = "Bernoulli"
    bernoulli = stats.bernoulli(p)
    x = np.arange(-1, 3)
    fmp = bernoulli.pmf(x) # Función de Masa de Probabilidad
    Fp = bernoulli.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
    return 1
# Distribuciones continuas
# Distribución Normal
def normalDist(mu, sigma):
    # Graficando Binomial
    name = "Normal"
    normal = stats.norm(mu, sigma)
    x = np.linspace(normal.ppf(0.0001),
                    normal.ppf(0.9999), 100)
    fmp = normal.pdf(x) # Función de Masa de Probabilidad
    Fp = normal.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistContinua(x, fmp, Fp, rango1, rango2, name)
    return 1

def logNormalDist(sigma):
    # Graficando Binomial
    name = "Log-Normal"
    logNormal = stats.lognorm(sigma)
    x = np.linspace(logNormal.ppf(0),
                    logNormal.ppf(0.9999), 100)
    fmp = logNormal.pdf(x) # Función de Masa de Probabilidad
    Fp = logNormal.cdf(x)
    maxX = np.amax(fmp)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistContinua(x, fmp, Fp, rango1, rango2, name)
    return 1

def expDist(alfa):
    # Graficando Binomial
    name = "Exponencial"
    exponencial = stats.expon(alfa)
    x = np.linspace(exponencial.ppf(0),
                    exponencial.ppf(0.9999), 100)
    fmp = exponencial.pdf(x) # Función de Masa de Probabilidad
    Fp = exponencial.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistContinua(x, fmp, Fp, rango1, rango2, name)
    return 1

def gammaDist(alfa, beta):
    # Graficando Binomial
    name = "Gamma"
    gamma = stats.gamma(alfa, scale = 1 / beta)
    x = np.linspace(gamma.ppf(0),
                    gamma.ppf(0.9999), 100)
    fmp = gamma.pdf(x) # Función de Masa de Probabilidad
    Fp = gamma.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistContinua(x, fmp, Fp, rango1, rango2, name)
    return 1

def chiCuadradoDist(df):
    # Graficando Chi cuadrado
    name = "Chi Cuadrado"
    chiC = stats.chi2(df)
    x = np.linspace(chiC.ppf(0),
                    chiC.ppf(0.9999), 100)
    fmp = chiC.pdf(x) # Función de Masa de Probabilidad
    Fp = chiC.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistContinua(x, fmp, Fp, rango1, rango2, name)
    return 1

def tDist(df):
    # Graficando t de student
    name =  "t de Student"
    t = stats.t(df)
    x = np.linspace(t.ppf(0.00001),
                    t.ppf(0.99999), 100)
    fmp = t.pdf(x) # Función de Masa de Probabilidad
    Fp = t.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistContinua(x, fmp, Fp, rango1, rango2, name)
    return 1

def fDist(df1, df2):
    # Graficando F
    name = "F"
    f = stats.f(df1, df2)
    x = np.linspace(f.ppf(0.0001),
                    f.ppf(0.9999), 100)
    fmp = f.pdf(x) # Función de Masa de Probabilidad
    Fp = f.cdf(x)
    rango1 = [np.amin(x) - 0.025, np.amax(x) + 0.025,
              0, np.amax(fmp) + 0.05]
    rango2 = [np.amin(x) - 0.025, np.amax(x) + 0.05,
              0, 1.02]
    #Imprimir datos:
    resumen = {'X': x, 'P(X=x) ': fmp, 'P(X\u2264x)': Fp}
    resumen = pd.DataFrame(resumen)
    print(resumen)
    #
    graficarDistContinua(x, fmp, Fp, rango1, rango2, name)
    return 1

def graficarDistContinua(x, fmp, Fp, rango1, rango2, name):
    fig, (ax1,ax2) = plt.subplots(1, 2, constrained_layout=True)
    #Gráfica de la Función de Masa de Probabilidad
    ax1.plot(x, fmp)
    ax1.set_title('Distribución ' + name)
    ax1.set_ylabel('Probabilidad: F(X = x)')
    ax1.set_xlabel('Valores')
    ax1.axis(rango1)
    ax1.grid(True)
    #Grafíca de la Función de probabilidad acumulada
    ax2.plot(x, Fp)
    ax2.set_title('Distribución ' + name + ' Acumulada')
    ax2.set_ylabel('F(X \u2264 x)')
    ax2.set_xlabel('Valores')
    ax2.axis(rango2)
    ax2.grid(True)
    plt.show()
    return 1

def graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name):
    fig, (ax1,ax2) = plt.subplots(1, 2, constrained_layout=True)
    #Gráfica de la Función de Masa de Probabilidad
    ax1.plot(x, fmp, '--')
    ax1.vlines(x, 0, fmp, colors='r', lw=5, alpha=0.5)
    ax1.set_title('Distribución ' + name)
    ax1.set_ylabel('Probabilidad: F(X = x)')
    ax1.set_xlabel('Valores')
    ax1.axis(rango1)
    ax1.grid(True)
    #Grafíca de la Función de probabilidad acumulada
    ax2.plot(x, Fp, '--')
    ax2.vlines(x, 0, Fp, colors='b', lw=5, alpha=0.5)
    ax2.set_title('Distribución ' + name + ' Acumulada')
    ax2.set_ylabel('F(X \u2264 x)')
    ax2.set_xlabel('Valores')
    ax2.axis(rango2)
    ax2.grid(True)
    plt.show()
    return 1

#Operaciones básicas: 
def fact(a):
    return factorial(a)

def combination(n, k):
    return (factorial(n))/(factorial(k) * factorial(n - k))

def combinationRep(n, k):
    return (factorial(n + k - 1))/(factorial(k) * factorial(n - 1))

def permutation(n, k):
    return (combination(n,k) * factorial(k))

def permutationRep(n, k):
    return (n**k)

#Menú principal:
def menuPrincipal():

    print("MENÚ PRINCIPAL")
    print("----------------------------------")
    print("OPERACIONES BÁSICAS:")
    print("----------------------------------")
    print("1. FACTORIAL")
    print("2. COMBINACIÓN")
    print("3. COMBINACIÓN CON REPETICIÓN")
    print("4. PERMUTACIÓN")
    print("5. PERMUTACIÓN CON REPETICIÓN")
    print("----------------------------------")
    print("DISTRIBUCIONES DISCRETAS:")
    print("6. POISSON")
    print("7. BINOMIAL")
    print("8. GEOMÉTRICA I")
    print("9. GEOMÉTRICA II")
    print("10. HIPERGEOMÉTRICA")
    print("11. BERNOULLI")
    print("12. BINOMIAL NEGATIVA II")
    print("13. BINOMIAL NEGATIVA I")
    print("----------------------------------")
    print("DISTRIBUCIONES CONTINUAS:")
    print("----------------------------------")
    print("14. NORMAL")
    print("15. CHI CUADRADO")
    print("16. LOG NORMAL")
    print("17. t - STUDENT")
    print("18. F de FISCHER")
    print("19. GAMMA")
    print("20. EXPONENCIAL")    

    while True:
        try:
            print("Seleccione una opción:")
            num = int(input("  -->"))
        except ValueError:
            print("¡Ingresa un número del 1 al 20!")
        except KeyboardInterrupt:
            print("¡Presionaste Ctrl + C!")
        else:
            if(num == 1):
                while True:
                    try:
                        n = int(input("Ingrese el valor de N: "))
                    except ValueError:
                        print("¡Ingresa un número del 1 al 20!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        resultado1 = fact(n)
                        print(n,"! = ",resultado1)
                        menuPrincipal()
            elif(num == 2):
                while True:
                    try:
                        n = int(input("Ingrese el valor de N: "))
                    except ValueError:
                        print("¡Ingresa un número del 1 al 20!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else: 
                        while True:
                            try:
                                k = int(input("Ingrese el valor de K: "))
                            except ValueError:
                                print("¡Ingresa un número entero!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                resultado2 = combination(n,k)
                                print(n,"C", k, " = ", resultado2)
                                menuPrincipal()
            elif(num == 3):
                while True:
                    try:
                        n = int(input("Ingrese el valor de N: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else: 
                        while True:
                            try:
                                k = int(input("Ingrese el valor de K: "))
                            except ValueError:
                                print("¡Ingresa un número entero!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                resultado3 = combinationRep(n,k)
                                print(n, "CR", k, " = ", resultado3)
                                menuPrincipal()
            elif(num == 4):
                while True:
                    try:
                        n = int(input("Ingrese el valor de N: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                k = int(input("Ingrese el valor de K: "))
                            except ValueError:
                                print("¡Ingresa un número entero!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                resultado4 = permutation(n,k)
                                print(n, "P", k, " = ", resultado4)
                                menuPrincipal()
            elif(num == 5):
                while True:
                    try:
                        n = int(input("Ingrese el valor de N: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                k = int(input("Ingrese el valor de K: "))
                            except ValueError:
                                print("¡Ingresa un número entero!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                resultado5 = permutationRep(n,k)
                                print(n, "PR", k, " = ",resultado5)
                                menuPrincipal()
            elif(num == 6):
                while True:
                    try:
                        l = float(input("Ingrese el valor de \u03BB:"))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        res1 = poissonDist(l)
                        menuPrincipal()
            elif(num == 7):
                while True:
                    try:
                        N = int(input("Ingrese el valor de N: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                P = float(input("Ingrese el valor de P: "))
                            except ValueError:
                                print("¡Ingresa un número!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                res1 = binDist(N, P)
                                menuPrincipal()
            elif(num == 8):
                while True:
                    try:
                        P = float(input("Ingrese el valor de P: "))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        res1 = geometricaDist(P)
                        menuPrincipal()
            elif(num == 9):
                while True:
                    try:
                        P = float(input("Ingrese el valor de P: "))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    if (P >= 1) or (P <= 0):
                        print("Ingrese un valor entre 0 y 1")
                    else:                
                        res1 = geometrica2Dist(P)
                        menuPrincipal()
            elif(num == 10):
                while True:
                    try:
                        M = int(input("Ingrese el valor de M: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                n = int(input("Ingrese el valor de n: "))
                            except ValueError:
                                print("¡Ingresa un número entero!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                while True:
                                    try:
                                        N = int(input("Ingrese el valor de N: "))
                                    except ValueError:
                                        print("¡Ingresa un número entero!")
                                    except KeyboardInterrupt:
                                        print("¡Presionaste Ctrl + C!")
                                    else:
                                        res1 = hiperGeoDist(M, n, N)
                                        menuPrincipal()
            elif(num == 11):
                while True:
                    try:
                        P = float(input("Ingrese el valor de P: "))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        res1 = bernoulliDist(P)
                        menuPrincipal()
            elif(num == 12):
                while True:
                    try:
                        N = int(input("Ingrese el valor de N: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                P = float(input("Ingrese el valor de P: "))
                            except ValueError:
                                print("¡Ingresa un número!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                res1 = binNeg2Dist(N, P)
                                menuPrincipal()
            elif(num == 13):
                while True:
                    try:
                        k = int(input("Ingrese el valor de k: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                r = int(input("Ingrese el valor de r: "))
                            except ValueError:
                                print("¡Ingresa un número entero!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                while True:
                                    try:
                                        p = float(input("Ingrese el valor de p: "))
                                    except ValueError:
                                        print("¡Ingresa un número entero!")
                                    except KeyboardInterrupt:
                                        print("¡Presionaste Ctrl + C!")
                                    else:
                                        res1 = binNegDist(k, r, p)
                                        menuPrincipal()
            elif(num == 14):
                while True:
                    try:
                        M = float(input("Ingrese el valor de \u03BC: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                S = float(input("Ingrese el valor de \u03C3: "))
                            except ValueError:
                                print("¡Ingresa un número!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                res1 = normalDist(M, S)
                                menuPrincipal()
            elif(num == 15):
                while True:
                    try:
                        v = float(input("Ingrese el valor de v: "))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        res1 = chiCuadradoDist(v)
                        menuPrincipal()
            elif(num == 16):
                while True:
                    try:
                        s = float(input("Ingrese el valor de \u03C3: "))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        res1 = logNormalDist(s)
                        menuPrincipal()
            elif(num == 17):
                while True:
                    try:
                        v = float(input("Ingrese el valor de v: "))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        res1 = tDist(v)
                        menuPrincipal()
            elif(num == 18):
                while True:
                    try:
                        df1 = float(input("Ingrese el valor de \u03B1: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                df2 = float(input("Ingrese el valor de \u03B2: "))
                            except ValueError:
                                print("¡Ingresa un número!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                res1 = fDist(df1, df2)
                                menuPrincipal()
            elif(num == 19):
                while True:
                    try:
                        a = float(input("Ingrese el valor de \u03B1: "))
                    except ValueError:
                        print("¡Ingresa un número entero!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:
                        while True:
                            try:
                                b = float(input("Ingrese el valor de \u03B2: "))
                            except ValueError:
                                print("¡Ingresa un número!")
                            except KeyboardInterrupt:
                                print("¡Presionaste Ctrl + C!")
                            else:
                                res1 = gammaDist(a, b)
                                menuPrincipal()
            elif(num == 20):
                while True:
                    try:
                        a = float(input("Ingrese el valor de \u03B1: "))
                    except ValueError:
                        print("¡Ingresa un número!")
                    except KeyboardInterrupt:
                        print("¡Presionaste Ctrl + C!")
                    else:                
                        res1 = expDist(a)
                        menuPrincipal()
            else:
                menuPrincipal()

menuPrincipal()
