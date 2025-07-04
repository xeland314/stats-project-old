from cx_Freeze import setup, Executable

setup(name = "mainSimple" ,
      version = "1.0" ,
      description = "Calculadora de distribuciones estadísticas sencilla." ,
      executables = [Executable("mainSimple.py")])
