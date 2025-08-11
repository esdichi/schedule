import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# Mapeo español -> inglés para días y unidades (requerido por schedule)
mapa_dias = {
    "Lunes": "monday",
    "Martes": "tuesday",
    "Miércoles": "wednesday",
    "Jueves": "thursday",
    "Viernes": "friday",
    "Sábado": "saturday",
    "Domingo": "sunday",
}

mapa_unidades = {
    "Segundos": "seconds",
    "Minutos": "minutes",
    "Horas": "hours",
    "Días": "days",
    "Semanas": "weeks",
}


def generar_codigo():
    try:
        cantidad = int(spin_cantidad.get())
        if cantidad <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Introduce un número entero positivo.")
        return

    unidad_es = combo_unidad.get()
    unidad_en = mapa_unidades.get(unidad_es)
    dia_es = combo_dia.get()
    dia_en = mapa_dias.get(dia_es)
    usar_at = var_usar_at.get()
    hora = f"{spin_hora.get():0>2}:{spin_minuto.get():0>2}"

    codigo = f"schedule.every({cantidad}).{unidad_en}"

    if unidad_en == "weeks" and dia_en:
        codigo += f".{dia_en}"

    if usar_at and unidad_en in ["days", "weeks"]:
        codigo += f'.at("{hora}")'

    codigo += ".do(mi_funcion)"

    salida_codigo.config(state="normal")
    salida_codigo.delete(1.0, tk.END)
    salida_codigo.insert(tk.END, codigo)
    salida_codigo.config(state="disabled")


def actualizar_dia_semana(*args):
    if combo_unidad.get() == "Semanas":
        combo_dia.config(state="readonly")
    else:
        combo_dia.set("")
        combo_dia.config(state="disabled")

    if combo_unidad.get() in ["Días", "Semanas"]:
        check_at.config(state="normal")
    else:
        var_usar_at.set(False)
        check_at.config(state="disabled")


# Crear ventana principal
ventana = tk.Tk()
ventana.title("Generador avanzado de código schedule")
ventana.geometry("500x400")
ventana.resizable(False, False)

# Cantidad
tk.Label(ventana, text="¿Cada cuántos...? (Número)").pack(pady=5)
spin_cantidad = tk.Spinbox(ventana, from_=1, to=1000, width=10)
spin_cantidad.pack()

# Unidad
tk.Label(ventana, text="Unidad de tiempo:").pack(pady=5)
combo_unidad = ttk.Combobox(
    ventana, values=list(mapa_unidades.keys()), state="readonly"
)
combo_unidad.pack()
combo_unidad.set("Días")
combo_unidad.bind("<<ComboboxSelected>>", actualizar_dia_semana)

# Día de la semana
tk.Label(ventana, text="Día de la semana (opcional si es semanal):").pack(pady=5)
combo_dia = ttk.Combobox(
    ventana, values=list(mapa_dias.keys()), state="disabled"
)
combo_dia.pack()

# Hora
var_usar_at = tk.BooleanVar()
check_at = tk.Checkbutton(
    ventana, text='¿Añadir hora específica con .at("HH:MM")?', variable=var_usar_at
)
check_at.pack()
check_at.config(state="normal")

frame_hora = tk.Frame(ventana)
frame_hora.pack(pady=2)
spin_hora = tk.Spinbox(frame_hora, from_=0, to=23, width=5, format="%02.0f")
spin_hora.pack(side="left", padx=5)
tk.Label(frame_hora, text=":").pack(side="left")
spin_minuto = tk.Spinbox(frame_hora, from_=0, to=59, width=5, format="%02.0f")
spin_minuto.pack(side="left", padx=5)

# Botón generar
tk.Button(ventana, text="Generar código", command=generar_codigo).pack(pady=10)

# Resultado
tk.Label(ventana, text="Código generado en Python:").pack()
salida_codigo = tk.Text(ventana, height=4, width=60, wrap="word", state="disabled")
salida_codigo.pack(pady=5)

# Inicializar
actualizar_dia_semana()
ventana.mainloop()
