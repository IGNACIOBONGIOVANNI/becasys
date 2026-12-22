import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from becasys.styles import Colors, Fonts

class VerificationFormFrame(ctk.CTkFrame):
    """Formulario de registro/edición de verificaciones."""

    PROCESS_TYPES = ["beca", "socio", "reinscripción", "otro"]
    STATUS_TYPES = ["pendiente", "aprobado", "rechazado"]

    def __init__(self, master, app, db, **kwargs):
        super().__init__(master, fg_color=Colors.BACKGROUND, **kwargs)
        self.app = app
        self.db = db
        self.edit_id = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Content Card
        self.card = ctk.CTkFrame(self, fg_color="white", corner_radius=10)
        self.card.grid(row=0, column=0, padx=40, pady=40, sticky="nsew")

        self.card.grid_columnconfigure(1, weight=1)

        # Title
        ctk.CTkLabel(
            self.card,
            text="Gestión de Verificaciones",
            font=Fonts.HEADER,
            text_color=Colors.PRIMARY
        ).grid(row=0, column=0, columnspan=2, padx=20, pady=(20, 20), sticky="w")

        # Form Fields
        self._create_field("Nombre y apellido:", 1)
        self.name_var = tk.StringVar()
        self.entry_name = ctk.CTkEntry(self.card, textvariable=self.name_var, font=Fonts.BODY)
        self.entry_name.grid(row=1, column=1, sticky="ew", padx=20, pady=10)

        self._create_field("DNI:", 2)
        self.dni_var = tk.StringVar()
        self.entry_dni = ctk.CTkEntry(self.card, textvariable=self.dni_var, font=Fonts.BODY)
        self.entry_dni.grid(row=2, column=1, sticky="ew", padx=20, pady=10)

        self._create_field("Tipo de trámite:", 3)
        self.type_var = tk.StringVar(value=self.PROCESS_TYPES[0])
        self.combo_type = ctk.CTkComboBox(self.card, variable=self.type_var, values=self.PROCESS_TYPES, font=Fonts.BODY, state="readonly")
        self.combo_type.grid(row=3, column=1, sticky="ew", padx=20, pady=10)

        self._create_field("Estado:", 4)
        self.status_var = tk.StringVar(value=self.STATUS_TYPES[0])
        self.combo_status = ctk.CTkComboBox(self.card, variable=self.status_var, values=self.STATUS_TYPES, font=Fonts.BODY, state="readonly")
        self.combo_status.grid(row=4, column=1, sticky="ew", padx=20, pady=10)

        self._create_field("Observaciones:", 5)
        self.notes_text = ctk.CTkTextbox(self.card, height=100, font=Fonts.BODY)
        self.notes_text.grid(row=5, column=1, sticky="ew", padx=20, pady=10)

        # Buttons
        btns = ctk.CTkFrame(self.card, fg_color="transparent")
        btns.grid(row=6, column=0, columnspan=2, pady=30, padx=20, sticky="e")

        ctk.CTkButton(btns, text="Volver", command=self.app.show_main_menu,
                      fg_color="transparent", text_color="gray", hover_color=Colors.SECONDARY, border_width=1, border_color="gray").pack(side="left", padx=10)

        ctk.CTkButton(btns, text="Limpiar", command=self.clear_form,
                      fg_color=Colors.SECONDARY, text_color="black", hover_color="gray").pack(side="left", padx=10)

        ctk.CTkButton(btns, text="Guardar Registro", command=self.save,
                      fg_color=Colors.SUCCESS, hover_color="#219150").pack(side="left", padx=10)

    def _create_field(self, text, row):
        ctk.CTkLabel(self.card, text=text, font=Fonts.BODY, text_color=Colors.TEXT_MAIN).grid(row=row, column=0, sticky="e", padx=20, pady=10)

    def load_for_edit(self, vid: int):
        # Cargar datos para edición
        row = self.db.get_verification(vid)
        if not row:
            messagebox.showerror("Error", "Registro no encontrado.")
            return
        self.edit_id = vid
        self.name_var.set(row["full_name"])
        self.dni_var.set(row["dni"])  # manteniendo DNI fijo
        self.type_var.set(row["process_type"])
        self.status_var.set(row["status"])
        self.notes_text.delete("1.0", tk.END)
        self.notes_text.insert("1.0", row["notes"] or "")

    def clear_form(self):
        self.edit_id = None
        self.name_var.set("")
        self.dni_var.set("")
        self.type_var.set("")
        self.status_var.set("pendiente")
        self.notes_text.delete("1.0", tk.END)

    def save(self):
        # Validaciones básicas
        name = self.name_var.get().strip()
        dni = self.dni_var.get().strip()
        ptype = self.type_var.get().strip()
        status = self.status_var.get().strip()
        notes = self.notes_text.get("1.0", tk.END).strip()
        if not name or not dni or not ptype or not status:
            messagebox.showwarning("Validación", "Complete todos los campos obligatorios.")
            return
        # Guardar nuevo o actualizar
        try:
            if self.edit_id:
                self.db.update_verification(self.edit_id, name, dni, ptype, status, notes)
                messagebox.showinfo("OK", "Verificación actualizada correctamente.")
            else:
                self.db.create_verification(name, dni, ptype, status, notes, self.app.current_user["username"])
                messagebox.showinfo("OK", "Verificación registrada correctamente.")
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar: {e}")
