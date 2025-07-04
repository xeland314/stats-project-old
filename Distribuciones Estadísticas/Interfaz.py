from tkinter import *
from tkinter import ttk
from matplotlib.figure import Figure 
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg, NavigationToolbar2Tk)

class interfaz(object):
    def __init__(self, master):
        frame = Frame(master)
        frame.pack()
        self.master = master
        #Barra de opciones
        menubar = Menu(root)
        root.config(menu=menubar)
        #Archivo
        filemenu = Menu(menubar, tearoff=0)
        filemenu.add_command(label="Salir", command=root.destroy)
        menubar.add_cascade(label="Archivo", menu=filemenu)
        #Editar
        editMenu = Menu(menubar, tearoff=0)
        editMenu.add_command(label="Undo")
        editMenu.add_command(label="Redo")
        menubar.add_cascade(label="Editar", menu=editMenu)
        #Título central
        text = Label(master, text="Just do it")
        text.place(x=200,y=15)
    
def plot(): 
    fig = Figure(figsize = (5, 5), dpi = 100) 
    y = [i**2 for i in range(101)] 
    plot1 = fig.add_subplot(111) 
    plot1.plot(y) 
  
    canvas = FigureCanvasTkAgg(fig, master = root)   
    canvas.draw() 
    canvas.get_tk_widget().pack() 
    toolbar = NavigationToolbar2Tk(canvas, root) 
    toolbar.update() 
    canvas.get_tk_widget().pack() 

if __name__ == "__main__":
    root = Tk()
    interfaz(root)
    root.geometry("800x600")
    root.title("Calculadora Estadística")
    root.configure(bg="white")
    font = ("Arial", 13, "bold")


    def discretBotons():
        #Botones de las distribuciones discretas:
        #Boton Bernoulli:
        bernoulliBoton = Button(master = root, command = plot, 
                                height = 2, width = 15, text = "Bernoulli")
        bernoulliBoton.place(x=0, y=0)
        #Boton binomial:
        binomialBoton = Button(master = root, command = plot, 
                               height = 2, width = 15, text = "Binomial")
        binomialBoton.place(x=0, y=40)
        #Boton geometrica
        geoBoton = Button(master = root, command = plot, 
                            height = 2, width = 15, text = "Geométrica")
        geoBoton.place(x=0, y=80)
        #Boton hipergeometrica
        hiperGeoBoton = Button(master = root, command = plot, 
                                height = 2, width = 15, text = "Hipergeométrica")
        hiperGeoBoton.place(x=0, y=120)
        #Boton poisson
        poissonBoton = Button(master = root, command = plot, 
                                height = 2, width = 15, text = "Poisson")
        poissonBoton.place(x=0, y=160)

    def basicOpBotons():
        #Botones de las operaciones básicas
        #Boton Factorial:
        factorialBoton = Button(master = root, command = plot, 
                                height = 2, width = 15, text = "Factorial")
        factorialBoton.place(x=0, y=0)
        #Boton Combinación:
        combinacionBoton = Button(master = root, command = plot, 
                               height = 2, width = 15, text = "Combinacion")
        combinacionBoton.place(x=0, y=40)
        #Boton Comb con rep
        comRepetiBoton = Button(master = root, command = plot, 
                            height = 2, width = 15, text = "CombinaciónR")
        comRepetiBoton.place(x=0, y=80)
        #Boton Permutacion
        permutaBoton = Button(master = root, command = plot, 
                                height = 2, width = 15, text = "Permutación")
        permutaBoton.place(x=0, y=120)
        #Boton Permutacion con repeticion
        permuRepetBoton = Button(master = root, command = plot, 
                                height = 2, width = 15, text = "PermutaciónR")
        permuRepetBoton.place(x=0, y=160)
        
    #Lista de opciones
    opcion1 = Button(master = root, command = basicOpBotons(), 
                            height = 2, width = 18, text = "Operacion basica")
    opcion1.place(x=200, y=0)
    opcion2 = Button(master = root, command = discretBotons(), 
                            height = 2, width = 18, text = "Distribucion Discreta")
    opcion2.place(x=200, y=40)

    #var2 = StringVar()
    #var2.set((1,2,3,4))
    #lb = Listbox(root, listvariable=var2)
    #lb.pack()
    
    root.mainloop()



