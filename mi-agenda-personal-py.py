import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import datetime


class AgendaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Agenda Personal")
        self.root.geometry("800x600")

        # Estilo para los widgets
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"))
        style.configure("Treeview", font=("Arial", 10))

        # Configurar los contenedores (Frames)
        self.create_widgets()

    def create_widgets(self):
        # Frame superior para los campos de entrada y el botón de agregar
        input_frame = ttk.Frame(self.root, padding="10")
        input_frame.pack(fill="x")

        # Frame principal para la lista de eventos
        list_frame = ttk.Frame(self.root, padding="10")
        list_frame.pack(fill="both", expand=True)

        # Frame inferior para los botones de acción
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill="x")

        # --- Componentes del Frame de Entrada (input_frame) ---

        # Etiqueta y campo de entrada para la fecha (usando DateEntry)
        ttk.Label(input_frame, text="Fecha:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.date_entry = DateEntry(input_frame, width=12, background='darkblue', foreground='white', borderwidth=2)
        self.date_entry.grid(row=0, column=1, padx=5, pady=5)

        # Etiqueta y campo de entrada para la hora
        ttk.Label(input_frame, text="Hora (HH:MM):").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.time_entry = ttk.Entry(input_frame, width=15)
        self.time_entry.grid(row=0, column=3, padx=5, pady=5)

        # Etiqueta y campo de entrada para la descripción
        ttk.Label(input_frame, text="Descripción:").grid(row=0, column=4, padx=5, pady=5, sticky="w")
        self.desc_entry = ttk.Entry(input_frame, width=40)
        self.desc_entry.grid(row=0, column=5, padx=5, pady=5)

        # Botón para agregar el evento
        add_button = ttk.Button(input_frame, text="Agregar Evento", command=self.add_event)
        add_button.grid(row=0, column=6, padx=10, pady=5)

        # --- Componentes del Frame de la Lista (list_frame) ---

        # Definir las columnas para el Treeview
        columns = ("#1", "#2", "#3")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        self.tree.pack(fill="both", expand=True)

        # Configurar los encabezados de las columnas
        self.tree.heading("#1", text="Fecha")
        self.tree.heading("#2", text="Hora")
        self.tree.heading("#3", text="Descripción")

        # Ajustar el ancho de las columnas
        self.tree.column("#1", width=100)
        self.tree.column("#2", width=80)
        self.tree.column("#3", width=400)

        # Añadir una barra de desplazamiento
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # --- Componentes del Frame de Botones (button_frame) ---

        # Botón para eliminar el evento seleccionado
        delete_button = ttk.Button(button_frame, text="Eliminar Evento Seleccionado", command=self.delete_event)
        delete_button.pack(side="left", padx=5)

        # Botón para salir de la aplicación
        exit_button = ttk.Button(button_frame, text="Salir", command=self.root.destroy)
        exit_button.pack(side="right", padx=5)

    def add_event(self):
        """
        Añade un nuevo evento al Treeview.
        """
        # Obtener los valores de los campos de entrada
        date_val = self.date_entry.get_date()
        time_val = self.time_entry.get().strip()
        desc_val = self.desc_entry.get().strip()

        # Validar que los campos no estén vacíos
        if not time_val or not desc_val:
            messagebox.showwarning("Campos vacíos", "Por favor, completa todos los campos (Hora y Descripción).")
            return

        # Insertar los datos en el Treeview
        self.tree.insert("", "end", values=(date_val.strftime("%Y-%m-%d"), time_val, desc_val))

        # Limpiar los campos de entrada
        self.time_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)

    def delete_event(self):
        """
        Elimina el evento seleccionado del Treeview.
        """
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selección inválida", "Por favor, selecciona un evento para eliminar.")
            return

        # Diálogo de confirmación
        if messagebox.askyesno("Confirmar eliminación",
                               "¿Estás seguro de que quieres eliminar el evento seleccionado?"):
            self.tree.delete(selected_item)


# Ejecutar la aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = AgendaApp(root)
    root.mainloop()