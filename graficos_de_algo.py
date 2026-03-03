import tkinter as tk
from tkinter import messagebox

def seleccionados():
    lista=[]
    if var1.get()==1:
        lista.append("Python")
    if var2.get()==1:
        lista.append("Java")
    if var3.get()==1:
        lista.append("C++")
    print(f"los progamas que dominas son: {lista}")

ventana1 = tk.Tk()
ventana1.title=("Lenguajede programación")
ventana1.geometry("400x500")

var1=tk.IntVar()
var2=tk.IntVar()
var3=tk.IntVar()

etiqueta1=tk.Label(ventana1,text="selecciona el lengaje que sabes ocupar: ")
etiqueta1.pack(pady=20)

python=tk.Checkbutton(ventana1,text="Python")