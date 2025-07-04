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

def geometricaDist(p):
    # Graficando Binomial
    name = "Geométrica"
    P =  p # parametro de forma 
    geometrica = stats.geom(P) # Distribución
    x = np.arange(geometrica.ppf(0), geometrica.ppf(0.9999))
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
    graficarDistDiscreta(x, fmp, Fp, rango1, rango2, name)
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
    print("8. GEOMÉTRICA II")
    print("9. HIPERGEOMÉTRICA")
    print("10. BERNOULLI")
    print("11. BINOMIAL NEGATIVA I")
    print("12. BINOMIAL NEGATIVA II")
    print("----------------------------------")
    print("DISTRIBUCIONES CONTINUAS:")
    print("----------------------------------")
    print("13. NORMAL")
    print("14. CHI CUADRADO")
    print("15. UNIFORME")
    print("16. t - STUDENT")
    print("17. F de FISCHER")
    print("18. GAMMA")
    print("19. WEIBULL")
    print("20. EXPONENCIAL")    

    while True:
        try:
            print("Seleccione una opción:")
            num = int(input("  -->"))
    
    num = int(input("  -->"))
    if(num == 1):
        n = int(input("Ingrese el valor de N: "))
        resultado1 = fact(n)
        print(n,"! = ",resultado1)
        menuPrincipal()
    elif(num == 2):
        n = int(input("Ingrese el valor de N: "))
        k = int(input("Ingrese el valor de K: "))
        resultado2 = combination(n,k)
        print(n,"C", k, " = ", resultado2)
        menuPrincipal()
    elif(num == 3):
        n = int(input("Ingrese el valor de N: "))
        k = int(input("Ingrese el valor de K: "))
        resultado3 = combinationRep(n,k)
        print(n, "CR", k, " = ", resultado3)
        menuPrincipal()
    elif(num == 4):
        n = int(input("Ingrese el valor de N: "))
        k = int(input("Ingrese el valor de K: "))
        resultado4 = permutation(n,k)
        print(n, "P", k, " = ", resultado4)
        menuPrincipal()
    elif(num == 5):
        n = int(input("Ingrese el valor de N: "))
        k = int(input("Ingrese el valor de K: "))
        resultado5 = permutationRep(n,k)
        print(n, "PR", k, " = ",resultado5)
        menuPrincipal()
    elif(num == 6):
        l = float(input("Ingrese el valor de \u03BB:"))
        res1 = poissonDist(l)
        menuPrincipal()
    elif(num == 7):
        N = int(input("Ingrese el valor de N: "))
        P = float(input("Ingrese el valor de P: "))
        res1 = binDist(N, P)
        menuPrincipal()
    elif(num == 8):
        P = float(input("Ingrese el valor de P: "))
        res1 = geometricaDist(P)
        menuPrincipal()
    elif(num == 9):
        M = int(input("Ingrese el valor de M: "))
        n = int(input("Ingrese el valor de n: "))
        N = int(input("Ingrese el valor de N: "))
        res1 = hiperGeoDist(M, n, N)
        menuPrincipal()
    elif(num == 10):
        P = float(input("Ingrese el valor de P: "))
        res1 = bernoulliDist(P)
        menuPrincipal()
    else:
        menuPrincipal()

menuPrincipal()
