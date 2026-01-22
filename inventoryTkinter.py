import tkinter as tk
from tkinter import messagebox

inventario = {}

def agregar_producto():
    nombre = entry_nombre.get()
    
    try:
        cantidad = int(entry_cantidad.get())
    except ValueError:
        messagebox.showerror("Error", "La cantidad debe ser un número")
        return

    if nombre == "":
        messagebox.showerror("Error", "El nombre no puede estar vacío")
        return

    if nombre in inventario:
        inventario[nombre] += cantidad
    else:
        inventario[nombre] = cantidad

    label_resultado.config(text=f"{nombre} agregado. Total: {inventario[nombre]}")
    entry_nombre.delete(0, tk.END)
    entry_cantidad.delete(0, tk.END)

def buscar_producto():
    nombre = entry_nombre.get()

    if nombre in inventario:
        label_resultado.config(text=f"{nombre}: {inventario[nombre]} unidades")
    else:
        label_resultado.config(text="Producto no encontrado")

# --- Interfaz ---
ventana = tk.Tk()
ventana.title("Sistema de Inventario")
ventana.geometry("350x250")

tk.Label(ventana, text="Producto:").pack()
entry_nombre = tk.Entry(ventana)
entry_nombre.pack()

tk.Label(ventana, text="Cantidad:").pack()
entry_cantidad = tk.Entry(ventana)
entry_cantidad.pack()

tk.Button(ventana, text="Agregar producto", command=agregar_producto).pack(pady=5)
tk.Button(ventana, text="Buscar producto", command=buscar_producto).pack(pady=5)

label_resultado = tk.Label(ventana, text="", fg="blue")
label_resultado.pack(pady=10)

ventana.mainloop()
