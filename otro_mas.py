import tkinter as tk
from tkinter import messagebox

def mostrar_messagebox():
    messagebox.showinfo("Información", "Este es un mensaje de información.")

    messagebox.showwarning("Advertencia", "Este es un mensaje de advertencia.")

    messagebox.showerror("Error", "Este es un mensaje de error: ")

    respuesta = messagebox.askyesno ("Pregunta", "¿Te gusta Tkinter?")
    if respuesta:
        messagebox.showinfo("Respuesta", "¡Genial! Te gusta Tkinter.")
    else:
        messagebox.showinfo("Respuesta", "Oh, tal vez prefieras otra librería.")

    respuesta = messagebox.askokcancel("Confirmación", "¿Deseas continuar?")
    if respuesta:
        messagebox.showinfo("Respuesta", "Has elegido continuar.")
    else:
        messagebox.showinfo("Respuesta", "Has elegido cancelar.")

ventana1 = tk.Tk()
ventana1.title("Ejemplo de la los messagebox")
ventana1.geometry("300x300")
ventana1.config(bg="lightblue")

etiqueta_nose = tk.Label(ventana1, text="presiona el boton")
etiqueta_nose.pack(pady=10)

boton = tk.Button(ventana1, text="presioname", command=mostrar_messagebox)
boton.config(bg="blue")
boton.pack(pady=10)

boton1 = tk.Button(ventana1, text="salir",command=ventana1.destroy)
boton1.config(bg="blue")
boton1.pack(pady=10)

ventana1.mainloop()