


import tkinter as tk
from tkinter import messagebox


class ControlDJ:
    def __init__(self):
        # La pila inicia vacía
        self.proximas_canciones = []

    def esta_vacia(self):
        return len(self.proximas_canciones) == 0

    def agregar_cancion(self, cancion):
        self.proximas_canciones.append(cancion)

    def deshacer_ultima(self):
        if self.esta_vacia():
            return None
        return self.proximas_canciones.pop()

    def ver_siguiente(self):
        if self.esta_vacia():
            return None
        return self.proximas_canciones[-1]


class Aplicacion:
    def __init__(self, ventana):
        self.control = ControlDJ()

        ventana.title("Control de Canciones - DJ en vivo")
        ventana.geometry("420x430")
        ventana.resizable(False, False)

        # --- Encabezado ---
        tk.Label(
            ventana, text="Cola de próximas canciones",
            font=("Arial", 14, "bold")
        ).pack(pady=(15, 5))

        tk.Label(
            ventana, text="(la más reciente es la primera en salir)",
            font=("Arial", 9), fg="gray"
        ).pack(pady=(0, 10))

        # --- Entrada de texto ---
        frame_entrada = tk.Frame(ventana)
        frame_entrada.pack(pady=5)

        self.entrada_cancion = tk.Entry(frame_entrada, width=28, font=("Arial", 11))
        self.entrada_cancion.pack(side=tk.LEFT, padx=(0, 5))
        self.entrada_cancion.bind("<Return>", lambda event: self.agregar())

        tk.Button(
            frame_entrada, text="Agregar", command=self.agregar,
            bg="#4CAF50", fg="white"
        ).pack(side=tk.LEFT)

        # --- Botones de acción ---
        frame_botones = tk.Frame(ventana)
        frame_botones.pack(pady=10)

        tk.Button(
            frame_botones, text="Deshacer última", command=self.deshacer,
            bg="#f44336", fg="white", width=15
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame_botones, text="Ver siguiente", command=self.ver_siguiente,
            bg="#2196F3", fg="white", width=15
        ).grid(row=0, column=1, padx=5)

        # --- Lista visual de la pila ---
        tk.Label(ventana, text="Cola actual:", font=("Arial", 10, "bold")).pack(
            pady=(15, 0)
        )

        self.lista = tk.Listbox(ventana, width=45, height=10, font=("Arial", 10))
        self.lista.pack(pady=8)

        # --- Etiqueta de estado ---
        self.estado = tk.Label(ventana, text="Cola vacía.", fg="gray")
        self.estado.pack(pady=5)

        self.actualizar_lista()

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        # Se muestra de la más reciente (arriba de la pila) hacia abajo
        for cancion in reversed(self.control.proximas_canciones):
            self.lista.insert(tk.END, cancion)

    def agregar(self):
        cancion = self.entrada_cancion.get().strip()
        if not cancion:
            messagebox.showwarning("Aviso", "Escribe el nombre de una canción.")
            return
        self.control.agregar_cancion(cancion)
        self.entrada_cancion.delete(0, tk.END)
        self.estado.config(text=f'"{cancion}" agregada a la cola.', fg="green")
        self.actualizar_lista()

    def deshacer(self):
        cancion = self.control.deshacer_ultima()
        if cancion is None:
            messagebox.showinfo("Cola vacía", "No hay canciones para deshacer.")
            return
        self.estado.config(text=f'Se quitó "{cancion}".', fg="red")
        self.actualizar_lista()

    def ver_siguiente(self):
        cancion = self.control.ver_siguiente()
        if cancion is None:
            messagebox.showinfo("Cola vacía", "Aún no hay ninguna canción en la cola.")
            return
        messagebox.showinfo("Próxima canción", f'Sonará después:\n"{cancion}"')


if __name__ == "__main__":
    ventana = tk.Tk()
    app = Aplicacion(ventana)
    ventana.mainloop()
