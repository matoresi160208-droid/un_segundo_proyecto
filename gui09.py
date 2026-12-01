import tkinter as tk   # Interfaz grafica estándar
from tkinter import ttk, messagebox   # Controles temáticos y diálogos

class AplicacionEstudiantes:
    """Interfaz sencilla de resgistro local en memoria"""

    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title('Gestión de estudiantes')
        self.raiz.geometry('690x440')

        # Variables enlazadas a los campos de captura
        self.nombre = tk.StringVar()
        self.programa = tk.StringVar()

        # Marco del formulario: organiza los controles de entrada.
        formulario = ttk.LabelFrame(raiz, text='Datos del estudiante', padding=12)
        formulario.pack(fill='x', padx=15, pady=12)

        ttk.Label(formulario, text='Nombre:').grid(row=0, column=0, sticky='w')
        self.campo_nombre = ttk.Entry(formulario, textvariable=self.nombre, width=30)
        self.campo_nombre.grid(row=0, column=1, padx=8, pady=5)

        ttk.Label(formulario, text='Programa:').grid(row=1, column=0, sticky='w')
        self.lista_programa = ttk.Combobox(
            formulario, textvariable=self.programa,
            values=['ADSO', 'Tecnico en programación'], state='readonly')
        self.lista_programa.grid(row=1, column=1, padx=8, pady=5, sticky='ew')

        # El parametro command recibe la función, sin parentesis.
        ttk.Button(formulario, text='Agregar', command=self.agregar).grid(
            row=0, column=2, padx=12)
        ttk.Button(formulario, text='Limpiar', command=self.limpiar).grid(
            row=1, column=2, padx=12
        )

        # Crear tabla con dos columnas y encabezados visibles.
        marco_tabla = ttk.Frame(raiz, padding=(15, 2, 15, 2))
        marco_tabla.pack(fill='both', expand=True)
        self.tabla = ttk.Treeview(
            marco_tabla, columns=('nombre', 'programa'),
            show='headings', selectmode='extended')
        self.tabla.heading('nombre', text='Nombre')
        self.tabla.heading('programa', text='Programa')
        self.tabla.column('nombre', width=260)
        self.tabla.column('programa', width=260)

        # Vincular desplazamiento a la tabla
        desplazamiento = ttk.Scrollbar(
                marco_tabla, orient="vertical", commmannd=self.table.yview)
        self.tabla.configure(yscrollcommand=desplazamiento.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        desplazamiento.pack(side="right", fill="y")