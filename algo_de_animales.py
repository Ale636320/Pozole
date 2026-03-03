import tkinter as tk
from tkinter import Image,PhotoImage,ImageTk

ven1 = tk.Tk()
ven1.geometry("600x300")
ven1.config(bg="lightblue")

eti1=tk.Label (ven1, text="Reino Animal", bg="lightblue", font=("Arial", 23, "bold"))
eti1.pack()
frame1= tk.Frame (ven1)
frame1.pack(fill=tk.X, padx=10, pady=10)
imagen= Image.open("")
imagen = imagen.resize((400, 200)) # Redimensionar si es necesario
imagen_tk = ImageTk. PhotoImage(imagen)
label_imagen = tk. Label (frame1, image=imagen_tk)
label_imagen.grid(row=0, column=0, padx=5, pady=5)
frame2=tk.Frame(frame1)
frame2.grid(row=0, column=1, padx=5, pady=5)
var=tk.IntVar()
ele=tk.Radiobutton (frame2, text="Elefante", variable=var, value=1)
ele.pack()
jirafa=tk.Radiobutton (frame2, text="Jirafa", variable=var,value=2)
jirafa.pack()
castor=tk.Radiobutton (frame2, text="Castor", variable=var,value=3)
castor.pack()
leon=tk.Radiobutton (frame2, text="León", variable=var, value=4)
leon.pack()
