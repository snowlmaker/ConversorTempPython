import tkinter as tk
from tkinter import messagebox

def convertir_temperatura():
    try:
        if entrada_celsius.get():
            celsius = float(entrada_celsius.get())
            fahrenheit = (celsius * 9/5) + 32
            kelvin = celsius + 273.15
            
            entrada_fahrenheit.delete(0, tk.END)
            entrada_fahrenheit.insert(0, f"{fahrenheit:.2f}")
            
            entrada_kelvin.delete(0, tk.END)
            entrada_kelvin.insert(0, f"{kelvin:.2f}")
            
        elif entrada_fahrenheit.get():
            fahrenheit = float(entrada_fahrenheit.get())
            celsius = (fahrenheit - 32) * 5/9
            kelvin = celsius + 273.15
            
            entrada_celsius.delete(0, tk.END)
            entrada_celsius.insert(0, f"{celsius:.2f}")
            
            entrada_kelvin.delete(0, tk.END)
            entrada_kelvin.insert(0, f"{kelvin:.2f}")
            
        elif entrada_kelvin.get():
            kelvin = float(entrada_kelvin.get())
            celsius = kelvin - 273.15
            fahrenheit = (celsius * 9/5) + 32
            
            entrada_celsius.delete(0, tk.END)
            entrada_celsius.insert(0, f"{celsius:.2f}")
            
            entrada_fahrenheit.delete(0, tk.END)
            entrada_fahrenheit.insert(0, f"{fahrenheit:.2f}")
            
        else:
            messagebox.showerror("Error", "Ingrese un valor en un campo")
            
    except ValueError:
        messagebox.showerror("Error", "Ingrese un valor numerico valido")

def limpiar_campos():
    entrada_celsius.delete(0, tk.END)
    entrada_fahrenheit.delete(0, tk.END)
    entrada_kelvin.delete(0, tk.END)

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor de Temperatura")
ventana.geometry("400x250")

# Crear y colocar elementos
tk.Label(ventana, text="Conversor de Temperatura", font=("Arial", 14, "bold")).pack(pady=10)

# Campos de entrada
frame_entradas = tk.Frame(ventana)
frame_entradas.pack(pady=10)

tk.Label(frame_entradas, text="Celsius (C):", width=12, anchor="e").grid(row=0, column=0, padx=5, pady=5)
entrada_celsius = tk.Entry(frame_entradas, width=15)
entrada_celsius.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_entradas, text="Fahrenheit (F):", width=12, anchor="e").grid(row=1, column=0, padx=5, pady=5)
entrada_fahrenheit = tk.Entry(frame_entradas, width=15)
entrada_fahrenheit.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_entradas, text="Kelvin (K):", width=12, anchor="e").grid(row=2, column=0, padx=5, pady=5)
entrada_kelvin = tk.Entry(frame_entradas, width=15)
entrada_kelvin.grid(row=2, column=1, padx=5, pady=5)

# Botones
frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

btn_convertir = tk.Button(frame_botones, text="Convertir", command=convertir_temperatura, width=10)
btn_convertir.grid(row=0, column=0, padx=5)

btn_limpiar = tk.Button(frame_botones, text="Limpiar", command=limpiar_campos, width=10)
btn_limpiar.grid(row=0, column=1, padx=5)

btn_salir = tk.Button(frame_botones, text="Salir", command=ventana.quit, width=10)
btn_salir.grid(row=0, column=2, padx=5)

# Instrucciones
tk.Label(ventana, text="Ingrese un valor en un solo campo y presione Convertir", 
         font=("Arial", 9)).pack(pady=10)

# Ejecutar la aplicacion
ventana.mainloop()