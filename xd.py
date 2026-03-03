import tkinter as tk
from tkinter import messagebox

def mostrar_seleccion():
    seleccion = var.get()
    if seleccion == 1:
        messagebox.showinfo("Selección", "Opción 1 seleccionada")
    elif seleccion == 2:
        messagebox.showinfo("Selección", "Opción 2 seleccionada")
    elif seleccion == 3:
        messagebox.showinfo("Selección", "Opción 3 seleccionada")
    else:
        messagebox.showinfo("Cuidado", "no esta seleccionada ninguna")
root = tk.Tk()
root.title("Ejemplo de Radiobutton")
root.geometry("300x300")

var = tk. IntVar()
radiobutton1 = tk.Radiobutton(root, text="Opción 1", variable=var, value=1)
radiobutton1.pack(pady=5)
radiobutton2 = tk. Radiobutton (root, text="Opción 2", variable=var, value=2)
radiobutton2.pack(pady=5)
radiobutton3 = tk.Radiobutton(root, text="Opción 3", variable=var, value=3)
radiobutton3.pack(pady=5)

boton = tk.Button(root, text="Mostrar selección", command=mostrar_seleccion)
boton.pack(pady=10)

root.mainloop()