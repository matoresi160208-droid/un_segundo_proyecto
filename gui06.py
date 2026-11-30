import tkinter as tk
from tkinter import ttk, filedialog

raiz = tk.Tk()  # Ventana principal

def abrir_ayuda():
    ayuda = tk.Toplevel(raiz)  # Crear ventana secundaria
    ayuda.title("Ayuda")
    ttk.Label(ayuda, text="Use el botón para seleccionar un archivo").pack(padx=15, pady=15)

def seleccionar():
    ruta = filedialog.askopenfilename(title="Seleccionar archivo")
    if ruta:  # Una cancelación no selecciona archivo
        etiqueta.configure(text=ruta)


ttk.Button(raiz, text="Ayuda", command=abrir_ayuda).pack(pady=8)
ttk.Button(raiz, text="Abrir archivo", command=seleccionar).pack(pady=8)

etiqueta = ttk.Label(raiz, text="Sin archivo")
etiqueta.pack(pady=8)

raiz.mainloop()