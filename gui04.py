import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("Eventos")
nombre = tk.StringVar(value="")  # Estado conectado al campo
resultado = tk.StringVar(value="Escriba un nombre")  # Texto visible

def mostrar(event=None):  # event es opcional para botón y teclado
    valor = nombre.get().strip()  # Recuperar texto actualizado
    resultado.set(f"Bienvenido, {valor}" if valor else "Ingrese un nombre") # Actualizar el texto visible

campo = ttk.Entry(ventana, textvariable=nombre) # Empaquetar el campo de entrada
campo.pack(padx=20, pady=10) # Empaquetar con margen lateral y vertical
campo.bind("<Return>", mostrar)  # Enter ejecuta mostrar
ttk.Button(ventana, text="Mostrar", command=mostrar).pack() # Empaquetar el botón de mostrar
ttk.Label(ventana, textvariable=resultado).pack(pady=10) # Empaquetar la etiqueta de resultado
campo.focus_set()  # Ubicar el foco para escribir
ventana.mainloop()