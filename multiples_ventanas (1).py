import tkinter as tk
import webbrowser
from PIL import Image, ImageTk 

def ventana_principal():
    global ven1
    ven1=tk.Tk()
    ven1.title("Esta es mi ventana principal")
    ven1.geometry("600x300")
    ven1.config(bg="lightblue")

    eti1=tk.Label(ven1,text="Reino Animal",bg="lightblue",font=("Arial",23,"bold"))
    eti1.pack()
    frame1= tk.Frame(ven1)
    frame1.pack(fill=tk.X, padx=10, pady=10)
    imagen = Image.open("collection-of-zoo-animals-vector.jpg")
    imagen = imagen.resize((400, 200))  # Redimensionar si es necesario
    imagen_tk = ImageTk.PhotoImage(imagen) 
    label_imagen = tk.Label(frame1, image=imagen_tk)
    label_imagen.grid(row=0, column=0, padx=5, pady=5)
    frame2=tk.Frame(frame1)
    frame2.grid(row=0, column=1, padx=5, pady=5)
    var=tk.IntVar()
    ele=tk.Radiobutton(frame2,text="Elefante",variable=var,value=1)
    ele.pack()
    jirafa=tk.Radiobutton(frame2,text="Jirafa",variable=var,value=2)
    jirafa.pack()
    castor=tk.Radiobutton(frame2,text="Castor",variable=var,value=3)
    castor.pack()
    leon=tk.Radiobutton(frame2,text="León",variable=var,value=4)
    leon.pack()
    sorpresa=tk.Radiobutton(frame2,text="¿Sorpresa?",variable=var,value=5)
    sorpresa.pack()

    def informacion():
        seleccion=var.get()
        if seleccion==1:
            ventana_elefante()
        if seleccion==2:
            ventana_jirafa()
        if seleccion==3:
            ventana_castor()
        if seleccion==4:
            ventana_leon()
        if seleccion==5:
            sorpresa_uwu()


    boton1=tk.Button(ven1,text="Ver info",command=informacion)
    boton1.pack()

    ven1.mainloop()

def regresar_a_primera(ventana_actual):
    ventana_actual.destroy()  # Cerrar la segunda ventana
    ventana_principal()  # Volver a abrir la ventana principal

def ventana_elefante():
    global ven2
    ven1.destroy()
    ven2=tk.Tk()
    ven2.title("Información del elefante")
    ven2.geometry("700x500")
    ven2.config(bg="gray")

    eti2=tk.Label(ven2,text="Elefante",bg="gray",font=("Algerian",24,"bold"))
    eti2.pack(pady=10)

    frame3= tk.Frame (ven2)
    frame3.pack(fill=tk.X, padx=10, pady=10)
    imagen2 = Image.open("C:/Users/Jaime/Documents/Github/progavan/GUI_tkinter/ejercicios/elefante.jpg")
    imagen2 = imagen2.resize((400, 200)) # Redimensionar si es necesario
    imagen_tk2 = ImageTk. PhotoImage (imagen2)
    label_imagen2 = tk. Label (frame3, image=imagen_tk2)
    label_imagen2.grid(row=0, column=0, padx=5, pady=5)
    Texto1=tk.Label (frame3, text="Los elefantes o elefántidos son una familia de mamíferos placentarios " \
    "del orden proboscideos. Antiguamente se clasificaban, junto con otros mamíferos de piel gruesa,"\
    "en el orden, ahora inválido, de los paquidermos. Existen hoy en día tres especies " \
    "y diversas subespecies.", wraplength=250, justify="left")
    Texto1.grid(row=0, column=1, padx=5, pady=5)

    boton2=tk.Button(ven2,text="ir a ventana principal",command=lambda: regresar_a_primera(ven2) )
    boton2.pack(pady=30)

    ven2.mainloop()

def ventana_jirafa():
    global ven3
    ven1.destroy()
    ven3=tk.Tk()
    ven3.title("Información de la jirafa")
    ven3.geometry("700x500")
    ven3.config(bg="yellow")

    eti3=tk.Label(ven3,text="Jirafa",bg="yellow",font=("Algerian",24,"bold"))
    eti3.pack(pady=10)

    frame4= tk.Frame (ven3)
    frame4.pack(fill=tk.X, padx=10, pady=10)
    imagen3 = Image.open("C:/Users/Jaime/Documents/Github/progavan/GUI_tkinter/ejercicios/elefante.jpg")
    imagen3 = imagen3.resize((400, 200)) # Redimensionar si es necesario
    imagen_tk3 = ImageTk. PhotoImage (imagen3)
    label_imagen3 = tk. Label (frame4, image=imagen_tk3)
    label_imagen3.grid(row=0, column=0, padx=5, pady=5)
    Texto2=tk.Label (frame4, text="Es el mamífero terrestre más alto del mundo, " \
    "alcanzando hasta 6 metros de altura. Posee un cuello extremadamente largo que le permite comer hojas de los árboles más altos" \
    " y una lengua prensil que puede medir hasta 50 cm", wraplength=250, justify="left")
    Texto2.grid(row=0, column=1, padx=5, pady=5)

    boton3=tk.Button(ven3,text="ir a ventana principal",command=lambda: regresar_a_primera(ven3) )
    boton3.pack(pady=30)

    ven3.mainloop()

def ventana_castor():
    global ven4
    ven1.destroy()
    ven4=tk.Tk()
    ven4.title("Información del castor")
    ven4.geometry("700x500")
    ven4.config(bg="brown")

    eti4=tk.Label(ven4,text="Castor",bg="brown",font=("Algerian",24,"bold"))
    eti4.pack(pady=10)

    frame5= tk.Frame (ven4)
    frame5.pack(fill=tk.X, padx=10, pady=10)
    imagen4 = Image.open("C:/Users/Jaime/Documents/Github/progavan/GUI_tkinter/ejercicios/elefante.jpg")
    imagen4 = imagen4.resize((400, 200)) # Redimensionar si es necesario
    imagen_tk4 = ImageTk. PhotoImage (imagen4)
    label_imagen4 = tk. Label (frame5, image=imagen_tk4)
    label_imagen4.grid(row=0, column=0, padx=5, pady=5)
    Texto3=tk.Label (frame5, text="Es un roedor semiacuático conocido por ser un gran ingeniero de la naturaleza. "
    "Utiliza sus fuertes dientes incisivos para talar árboles y construir diques"
    " y madrigueras en ríos y lagos. Tiene una cola ancha y plana que usa para nadar y dar avisos de alerta.", wraplength=250, justify="left")
    Texto3.grid(row=0, column=1, padx=5, pady=5)

    boton4=tk.Button(ven4,text="ir a ventana principal",command=lambda: regresar_a_primera(ven4) )
    boton4.pack(pady=30)

    ven4.mainloop()

def ventana_leon():
    global ven5
    ven1.destroy()
    ven5=tk.Tk()
    ven5.title("Información del leon")
    ven5.geometry("700x500")
    ven5.config(bg="lightorange")

    eti5=tk.Label(ven5,text="Leon",bg="lightorange",font=("Algerian",24,"bold"))
    eti5.pack(pady=10)

    frame6= tk.Frame (ven5)
    frame6.pack(fill=tk.X, padx=10, pady=10)
    imagen5 = Image.open("C:/Users/Jaime/Documents/Github/progavan/GUI_tkinter/ejercicios/elefante.jpg")
    imagen5 = imagen5.resize((400, 200)) # Redimensionar si es necesario
    imagen_tk5 = ImageTk. PhotoImage (imagen5)
    label_imagen5 = tk. Label (frame6, image=imagen_tk5)
    label_imagen5.grid(row=0, column=0, padx=5, pady=5)
    Texto4=tk.Label (frame6, text="Los elefantes o elefántidos son una familia de mamíferos placentarios " \
    "del orden proboscideos. Antiguamente se clasificaban, junto con otros mamíferos de piel gruesa,"\
    "en el orden, ahora inválido, de los paquidermos. Existen hoy en día tres especies " \
    "y diversas subespecies.", wraplength=250, justify="left")
    Texto4.grid(row=0, column=1, padx=5, pady=5)

    boton5=tk.Button(ven5,text="ir a ventana principal",command=lambda: regresar_a_primera(ven5) )
    boton5.pack(pady=30)

    ven5.mainloop()

def sorpresa_uwu():
    webbrowser.open("https://www.youtube.com/watch?v=xKME4vuUsvA")

ventana_principal()