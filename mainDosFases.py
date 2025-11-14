from tkinter import *
from Principal import *

# Paleta de colores (puedes personalizar estos valores)
COLOR_FONDO = "#F0F8FF"  # Azul claro muy suave
COLOR_PRIMARIO = "#2E5A88"  # Azul medio
COLOR_SECUNDARIO = "#E6F3FF"  # Azul muy claro
COLOR_TEXTO = "#2A2A2A"  # Gris oscuro
COLOR_BOTONES = "#4CAF50"  # Verde fresco
COLOR_HOVER = "#45a049"  # Verde oscuro para hover

# Configuración de fuentes
FUENTE_TITULOS = ("Arial", 12, "bold")
FUENTE_NORMAL = ("Arial", 10)

# Estilo para los Entry
estilo_entry = {
    "bg": "white",
    "fg": COLOR_TEXTO,
    "font": FUENTE_NORMAL,
    "relief": "sunken",
    "borderwidth": 2,
    "width": 7
}

# Estilo para los botones
estilo_boton = {
 "bg": COLOR_BOTONES,
 "fg": "white",
 "font": FUENTE_NORMAL,
 "activebackground": COLOR_HOVER,
 "activeforeground": "white",
 "relief": "groove",
 "borderwidth": 2
}

class matrizDatos:

    def __init__(self, master):

        frame = Frame(master)
        frame.pack(side=TOP)

        minMax = ["max","min"] #max min si da error
        self.opcion = StringVar()
        self.opcion.set(minMax[0])

        # Estilo para todos los labels
        estilo_label = {
            "bg": COLOR_FONDO,
            "fg": COLOR_PRIMARIO,
            "font": FUENTE_NORMAL
        }


        self.titulo = Label(frame,text="Seleccione el tipo de optimizacion:", **estilo_label)
        self.titulo.grid(row=1,column=0,sticky=W)#columna 0

        self.menuOpciones = OptionMenu(frame,self.opcion,*minMax)
        self.menuOpciones.configure(bg=COLOR_SECUNDARIO, fg=COLOR_TEXTO, font=FUENTE_NORMAL)
        self.menuOpciones.grid(row=1,column=1, sticky=W)

         # Estilo para los Spinbox
        estilo_spinbox = {
            "bg": "white",
            "fg": COLOR_TEXTO,
            "font": FUENTE_NORMAL,
            "relief": "sunken",
            "width": 10
        }

        self.space = Label(frame,text=" ")
        self.space.grid(row=2, columnspan=2, sticky=W) #ocupa ambas columnas

        #Variables Columna 0
        self.varLab = Label(frame,text="Cantidad de Variables", **estilo_label)
        self.varLab.grid(row=3,column=0,sticky=W)
        self.variables = Spinbox(frame,from_=2, to=5,state="readonly",**estilo_spinbox)
        self.variables.grid(row=4, column= 0, sticky=W)

        #Restrinciones Columna 1
        self.resLab = Label(frame,text="Cantidad de Restricciones", **estilo_label)
        self.resLab.grid(row=3,column=1, sticky=W)
        self.restricciones = Spinbox(frame,from_=2, to=5,state="readonly", **estilo_spinbox)
        self.restricciones.grid(row=4, column= 1,sticky=W)
        lin = Label(frame,text="")
        lin.grid(row=5,columnspan=2 ,sticky=W)
        self.button = Button(
            frame,text="Aceptar",
            command = lambda:self.funcionObjetivo(master,self.opcion,self.variables,self.restricciones,self.button), **estilo_boton)
        self.button.grid(row=6, columnspan=2, pady=10, sticky=EW, padx=5)


    def funcionObjetivo(self,master,opcion,variables,restricciones,boton):
        boton.destroy()
        vas = int(variables.get())
        res = int(restricciones.get())
        frame2 = Frame(master)
        frame2.pack(side=TOP)
        columCount = 0
        func = Label(frame2,text=opcion.get()+" = ")
        func.grid(row=0,column=columCount)
        columCount+=1
        funcEspacios = []
        funcEspacios.append([])
        for i in range(0,vas):
            cuadrito = Entry(frame2, **estilo_entry)
            funcEspacios[0].append(cuadrito)       
            cuadrito.grid(row=0,column=columCount)
            columCount+=1
            x = "x"+str(i+1)
            xpos = Label(frame2,text=x)
            xpos.grid(row=0,column=columCount)
            columCount+=1
            if i+1!=vas:
                suma = Label(frame2,text=" + ")
                suma.grid(row=0,column=columCount)
                columCount+=1
        lin = Label(frame2,text="")
        lin.grid(row=9,sticky=W)
        self.buttonx = Button(
            frame2,text="Aceptar",
            command = lambda:self.restriccionesLlenar(master,self.opcion,vas,res,funcEspacios,self.buttonx), **estilo_boton)
        self.buttonx.grid(row=8, columnspan=3, pady=10, sticky=EW, padx=(5, 0))
        
    def restriccionesLlenar(self,master,opcion,variables,restricciones,funcEspacios,buttonx):
        buttonx.destroy()
        for p in funcEspacios:
            for q in p:
                q.config(state="readonly")
        frame4 = Frame(master)
        frame4.pack()
        for i in range(0,restricciones):
            columCount=0
            funcEspacios.append([])
            for y in range(0,variables):
                cuadrito = Entry(frame4,**estilo_entry)
                funcEspacios[i+1].append(cuadrito)       
                cuadrito.grid(row=i,column=columCount)
                columCount+=1
                x = "x"+str(y+1)
                xpos = Label(frame4,text=x)
                xpos.grid(row=i,column=columCount)
                columCount+=1
                if y+1!=variables:
                    suma = Label(frame4,text=" + ")
                    suma.grid(row=i,column=columCount)
                    columCount+=1
            simbolo = [">=","<=","="]
            self.simb = StringVar()
            self.simb.set(simbolo[0])
            self.menuOpciones = OptionMenu(frame4,self.simb,*simbolo)
            self.menuOpciones.grid(row=i,column=columCount)
            columCount+=1
            cuadrito = Entry(frame4,**estilo_entry)
            funcEspacios[i+1].append(cuadrito)       
            cuadrito.grid(row=i,column=columCount)
            columCount+=1
            funcEspacios[i+1].append(self.simb)
        lin = Label(frame4,text="")
        lin.grid(row=9,sticky=W)
        self.button2 = Button(
        frame4,text="Aceptar",
        command = lambda:self.printear(master,self.opcion,variables,restricciones,funcEspacios,self.button2,frame4),**estilo_boton)
        self.button2.grid(row=10, columnspan=2, pady=10, sticky=EW, padx=5)

    def printear(self,master,opcion,variables,restricciones,funcEspacios,button2,frame4):
        button2.destroy()
        simbolos = []
        for s in range(1,len(funcEspacios)):            #simbolos de restricciones
            simbolos.append(funcEspacios[s][-1].get())
        resultado = []
        resultado.append(opcion.get())        
        resultado.append(str(variables)+","+str(restricciones)) 
        linea = []
        for x in funcEspacios[0]:
            linea.append(x.get())
        resultado.append(linea)         
        for x in range(1,restricciones+1):
            linea = []
            for y in range(0,len(funcEspacios[x])-1):
                linea.append(funcEspacios[x][y].get())
            linea.append(simbolos[x-1])
            resultado.append(linea)     
        resultado = self.estandarizarResultado(resultado)
        frame5 = Frame(master)
        frame5.pack(side=BOTTOM)
        ulabel = Label(frame5)
        ulabel.grid(row=0)
        main(resultado)
        archivo=open("solucionDosFases","r")
        lineas = archivo.readlines()
        lineaUltima = lineas[-1]
        ulabel.config(text=lineaUltima)

    def estandarizarResultado(self,resultadoAux):
        arregloString = []
        arregloString.append(resultadoAux[0])
        arregloString.append(resultadoAux[1])
        for i in range(2, len(resultadoAux)):
            x=""
            for j in range(len(resultadoAux[i])):
                if j < len(resultadoAux[i])-1:
                    x = x + str(resultadoAux[i][j]) + ','
                else:
                    x = x + str(resultadoAux[i][j])
            arregloString.append(x)
            
        return arregloString

root =Tk()
root.geometry("600x400")
root.resizable(True, False)
root.title("𝓜𝓮𝓽𝓸𝓭𝓸 𝓭𝓸𝓼 𝓯𝓪𝓼𝓮𝓼 [ 𝓟𝓻𝓸𝓰𝓻𝓪𝓶𝓪𝓬𝓲𝓸𝓷 𝓵𝓲𝓷𝓮𝓪𝓵 ]")

# Obtener el tamaño de la pantalla
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Establecer el tamaño de la ventana
window_width = 600
window_height = 400

# Calcular la posición x e y para centrar la ventana
position_x = int((screen_width / 2) - (window_width / 2))
position_y = int((screen_height / 2) - (window_height / 2))

# Configurar la geometría de la ventana para centrarla
root.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")

matriz = matrizDatos(root)     
#objeto matriz
root.mainloop()