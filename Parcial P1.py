import tkinter as tk
from tkinter import messagebox
from collections import deque

cola = deque()

# Trabajo Angel Daniel cortes Garcia, Tomas Alejandro Garcia Benavides Parcial primer corte 

def registrar():
    nombre = entrada_nombre.get()
    nota = entrada_nota.get()

    if nombre == "" or nota == "":
        messagebox.showwarning("Error", "Ingrese nombre y su nota")
        return

    estudiante = {"nombre": nombre, "nota": nota}
    cola.append(estudiante)

    actualizar_lista()

    entrada_nombre.delete(0, tk.END)
    entrada_nota.delete(0, tk.END)

def procesar():
    if len(cola) == 0:
        messagebox.showinfo("Info", "No hay estudiantes en espera")
    else:
        estudiante = cola.popleft()
        messagebox.showinfo("Procesando", f"Estudiante: {estudiante['nombre']}\nNota: {estudiante['nota']}")
        actualizar_lista()

def eliminar_ultimo():
    if len(cola) == 0:
        messagebox.showinfo("Info", "No hay registros")
    else:
        eliminado = cola.pop()
        messagebox.showinfo("Eliminado", f"Se eliminó: {eliminado['nombre']}")
        actualizar_lista()

def contar():
    messagebox.showinfo("Cantidad", f"Estudiantes en la cola: {len(cola)}")

def actualizar_lista():
    lista.delete(0, tk.END)
    for e in cola:
        lista.insert(tk.END, f"{e['nombre']} - {e['nota']}")

ventana = tk.Tk()
ventana.title("Sistema de Registro de Notas Tomas y Daniel")
ventana.geometry("400x400")

tk.Label(ventana, text="Nombre del estudiante").pack()
entrada_nombre = tk.Entry(ventana)
entrada_nombre.pack()

tk.Label(ventana, text="Nota").pack()
entrada_nota = tk.Entry(ventana)
entrada_nota.pack()

tk.Button(ventana, text="Registrar a un nevo estudiante", command=registrar).pack(pady=5)
tk.Button(ventana, text="Procesar la Nota", command=procesar).pack(pady=5)
tk.Button(ventana, text="Eliminar al ultimo", command=eliminar_ultimo).pack(pady=5)
tk.Button(ventana, text="Cantidad de Estudiantes", command=contar).pack(pady=5)

tk.Label(ventana, text="Lista de estudiantes").pack()

lista = tk.Listbox(ventana)
lista.pack(fill=tk.BOTH, expand=True)

ventana.mainloop()