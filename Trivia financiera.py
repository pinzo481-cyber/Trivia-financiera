import tkinter as tk
from tkinter import messagebox, ttk

class TriviaFinanciera:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Trivia Financiera")
        self.ventana.geometry("750x600")
        self.ventana.resizable(False, False)

        # Variables del jugador
        self.nombre = ""
        self.puntaje = 0
        self.indice = 0

        # Preguntas financieras
        self.preguntas = [
            {"pregunta": "Si pides un crédito de $10,000,000 al 12% anual, ¿qué opción genera MENOS intereses totales?",
             "opciones": ["12 meses", "24 meses", "36 meses", "48 meses"], "respuesta": 0},
            {"pregunta": "Un crédito con tasa fija vs. tasa variable, ¿qué ventaja tiene la tasa fija?",
             "opciones": ["Pagas menos siempre", "Tienes certeza del valor de la cuota", "No pagas intereses", "El banco asume el riesgo"], "respuesta": 1},
            {"pregunta": "Si ahorras $500,000 mensuales al 6% anual, ¿qué pasa con interés compuesto?",
             "opciones": ["Tu dinero crece más que con interés simple", "Tu dinero crece igual que interés simple", "Tu dinero se devalúa", "No cambia nada"], "respuesta": 0},
            {"pregunta": "Si comparas dos créditos con la misma tasa de interés, ¿qué plazo te conviene?",
             "opciones": ["El más corto", "El más largo", "Da igual el plazo", "El banco decide"], "respuesta": 0},
            {"pregunta": "¿Qué significa liquidez en finanzas?",
             "opciones": ["La capacidad de generar ingresos altos", "La facilidad de convertir activos en efectivo", "El valor de los intereses", "El ahorro mensual obligatorio"], "respuesta": 1},
            {"pregunta": "Un crédito de $5,000,000 a 24 meses tiene cuota de $275,000. Otro a 36 meses tiene cuota de $200,000. ¿Cuál pagas menos en total?",
             "opciones": ["24 meses", "36 meses", "Son iguales", "Depende del banco"], "respuesta": 0},
            {"pregunta": "¿Qué es mejor para un inversionista conservador?",
             "opciones": ["Invertir en acciones especulativas", "Invertir en renta fija o CDT", "Invertir en criptomonedas", "Gastar en consumo inmediato"], "respuesta": 1},
            {"pregunta": "¿Qué indicador compara mejor la rentabilidad de un crédito?",
             "opciones": ["La tasa nominal", "La tasa efectiva anual (EA)", "La cuota mensual", "El monto total prestado"], "respuesta": 1},
            {"pregunta": "Si ahorras $1,000,000 hoy al 10% anual compuesto, ¿cuánto tendrás en 2 años?",
             "opciones": ["$1,200,000", "$1,210,000", "$1,100,000", "$1,000,000"], "respuesta": 1},
            {"pregunta": "Al evaluar un préstamo, ¿qué es más importante?",
             "opciones": ["El monto prestado", "La tasa de interés y el plazo", "El banco que lo ofrece", "Si es a cuota fija o variable"], "respuesta": 1}
        ]

        # Pantalla inicial
        self.pantalla_inicio()

        self.ventana.mainloop()

    def pantalla_inicio(self):
        self.frame_inicio = tk.Frame(self.ventana)
        self.frame_inicio.pack(expand=True)

        tk.Label(self.frame_inicio, text="Bienvenido a la Trivia Financiera", font=("Arial", 18, "bold")).pack(pady=20)
        tk.Label(self.frame_inicio, text="Ingresa tu nombre:", font=("Arial", 12)).pack(pady=10)

        self.entry_nombre = tk.Entry(self.frame_inicio, font=("Arial", 12))
        self.entry_nombre.pack(pady=5)

        tk.Button(self.frame_inicio, text="Iniciar juego", font=("Arial", 12, "bold"), command=self.iniciar_juego).pack(pady=20)

    def iniciar_juego(self):
        nombre = self.entry_nombre.get().strip()
        if not nombre:
            messagebox.showwarning("Atención", "Por favor ingresa tu nombre.")
            return
        self.nombre = nombre
        self.frame_inicio.destroy()
        self.crear_interfaz()
        self.mostrar_pregunta()

    def crear_interfaz(self):
        # Barra de progreso
        self.progreso = ttk.Progressbar(self.ventana, orient="horizontal", length=650, mode="determinate")
        self.progreso.pack(pady=15)
        self.progreso["maximum"] = len(self.preguntas)

        # Etiqueta de puntaje
        self.etiqueta_puntaje = tk.Label(self.ventana, text="Puntaje: 0", font=("Arial", 12, "bold"))
        self.etiqueta_puntaje.pack()

        # Pregunta
        self.etiqueta_pregunta = tk.Label(self.ventana, text="", font=("Arial", 14), wraplength=600, justify="center")
        self.etiqueta_pregunta.pack(pady=20)

        # Opciones
        self.var_opcion = tk.IntVar()
        self.botones = []
        for i in range(4):
            b = tk.Radiobutton(self.ventana, text="", variable=self.var_opcion, value=i, font=("Arial", 12))
            b.pack(anchor="w", padx=100)
            self.botones.append(b)

        # Carita feedback
        self.carita_label = tk.Label(self.ventana, text="", font=("Arial", 40))
        self.carita_label.pack(pady=10)

        # Mensaje motivacional
        self.motivacion_label = tk.Label(self.ventana, text="", font=("Arial", 12, "italic"))
        self.motivacion_label.pack(pady=5)

        # Botón responder
        self.btn_responder = tk.Button(self.ventana, text="Responder", command=self.verificar_respuesta, font=("Arial", 12, "bold"))
        self.btn_responder.pack(pady=20)

    def mostrar_pregunta(self):
        if self.indice < len(self.preguntas):
            pregunta = self.preguntas[self.indice]
            self.etiqueta_pregunta.config(text=pregunta["pregunta"])
            for i, opcion in enumerate(pregunta["opciones"]):
                self.botones[i].config(text=opcion)
            self.var_opcion.set(-1)
            self.progreso["value"] = self.indice
            self.carita_label.config(text="")
            self.motivacion_label.config(text="")
        else:
            self.mostrar_resultado()

    def verificar_respuesta(self):
        seleccion = self.var_opcion.get()
        if seleccion == -1:
            messagebox.showwarning("Atención", "Por favor selecciona una opción.")
            return

        correcta = self.preguntas[self.indice]["respuesta"]
        if seleccion == correcta:
            self.puntaje += 1
            self.etiqueta_puntaje.config(text=f"Puntaje: {self.puntaje}")
            self.carita_label.config(text="😀", fg="green")
        else:
            self.carita_label.config(text="😢", fg="red")

        # 🔹 Mensaje motivacional dinámico
        total = len(self.preguntas)
        porcentaje_actual = int((self.puntaje / (self.indice+1)) * 100)

        if porcentaje_actual >= 80:
            mensaje = "🔥 ¡Excelente, vas muy bien, casi lo logras!"
        elif porcentaje_actual >= 60:
            mensaje = "💪 Sigue así, estás en buen camino."
        else:
            mensaje = "⚠️ Esfuérzate más, puedes mejorar."

        self.motivacion_label.config(text=mensaje)

        self.indice += 1
        self.ventana.after(1000, self.mostrar_pregunta)

    def mostrar_resultado(self):
        total = len(self.preguntas)
        porcentaje = int((self.puntaje / total) * 100)

        # 🔹 Limpiar toda la ventana antes de mostrar el resultado
        for widget in self.ventana.winfo_children():
            widget.destroy()

        # Nueva pantalla final
        final_frame = tk.Frame(self.ventana)
        final_frame.pack(expand=True)

        tk.Label(final_frame, text=f"Resultados de {self.nombre}", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(final_frame, text=f"Puntaje final: {self.puntaje}/{total} ({porcentaje}%)", font=("Arial", 14)).pack(pady=10)

        indicador = tk.Label(final_frame, text="", font=("Arial", 40, "bold"))
        indicador.pack(pady=20)

        if porcentaje >= 80:
            indicador.config(text="✅", fg="green")
            tk.Label(final_frame, text="¡Felicitaciones, ganaste! 🏆", font=("Arial", 14), fg="green").pack(pady=10)
        elif porcentaje >= 60:
            indicador.config(text="🟠", fg="orange")
            tk.Label(final_frame, text="¡Sigue estudiando para llegar a la meta! 📘", font=("Arial", 14), fg="orange").pack(pady=10)
        else:
            indicador.config(text="🔴", fg="red")
            tk.Label(final_frame, text="Lo siento, perdiste. ❌", font=("Arial", 14), fg="red").pack(pady=10)

        tk.Button(final_frame, text="Cerrar", font=("Arial", 12, "bold"), command=self.ventana.destroy).pack(pady=15)


if __name__ == "__main__":
    TriviaFinanciera()
