import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from becasys.styles import Colors, Fonts

class SearchFrame(ctk.CTkFrame):
    """Búsqueda con filtros y resultados en tabla."""

    def __init__(self, master, app, db, **kwargs):
        super().__init__(master, fg_color=Colors.BACKGROUND, **kwargs)
        self.app = app
        self.db = db

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        header = ctk.CTkFrame(self, fg_color="white", height=60, corner_radius=0)
        header.grid(row=0, column=0, sticky="ew")
        ctk.CTkLabel(header, text="Búsqueda de Registros", font=Fonts.HEADER, text_color=Colors.PRIMARY).pack(side="left", padx=30, pady=15)

        # Content Card
        self.card = ctk.CTkFrame(self, fg_color="white", corner_radius=10)
        self.card.grid(row=1, column=0, padx=30, pady=30, sticky="nsew")
        self.card.grid_columnconfigure(0, weight=1)
        self.card.grid_rowconfigure(1, weight=1)

        # Filter Section
        filters = ctk.CTkFrame(self.card, fg_color=Colors.BACKGROUND, corner_radius=8)
        filters.grid(row=0, column=0, sticky="ew", padx=20, pady=20)
        filters.grid_columnconfigure(3, weight=1)

        # Row 1 Filters
        ctk.CTkLabel(filters, text="Nombre:", font=Fonts.BODY).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.name_var = tk.StringVar()
        ctk.CTkEntry(filters, textvariable=self.name_var, width=200).grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(filters, text="DNI:", font=Fonts.BODY).grid(row=0, column=2, padx=10, pady=10, sticky="e")
        self.dni_var = tk.StringVar()
        ctk.CTkEntry(filters, textvariable=self.dni_var, width=150).grid(row=0, column=3, padx=10, pady=10, sticky="w")

        # Row 2 Filters
        ctk.CTkLabel(filters, text="Tipo:", font=Fonts.BODY).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.type_var = tk.StringVar()
        ctk.CTkComboBox(filters, variable=self.type_var, values=["", "beca", "socio", "reinscripción", "otro"], state="readonly", width=200).grid(row=1, column=1, padx=10, pady=10)

        ctk.CTkLabel(filters, text="Estado:", font=Fonts.BODY).grid(row=1, column=2, padx=10, pady=10, sticky="e")
        self.status_var = tk.StringVar()
        ctk.CTkComboBox(filters, variable=self.status_var, values=["", "pendiente", "aprobado", "rechazado"], state="readonly", width=150).grid(row=1, column=3, padx=10, pady=10, sticky="w")

        # Action Buttons
        btns = ctk.CTkFrame(filters, fg_color="transparent")
        btns.grid(row=2, column=0, columnspan=4, pady=10)

        ctk.CTkButton(btns, text="Limpiar Filtros", command=self.clear_filters,
                      fg_color="transparent", text_color="gray", hover_color=Colors.SECONDARY, border_width=1, border_color="gray").pack(side="left", padx=5)

        ctk.CTkButton(btns, text="Buscar", command=self.search,
                      fg_color=Colors.PRIMARY, hover_color=Colors.PRIMARY_HOVER).pack(side="left", padx=5)

        # Results Table
        table_container = ctk.CTkFrame(self.card, fg_color="transparent")
        table_container.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        table_container.grid_columnconfigure(0, weight=1)
        table_container.grid_rowconfigure(0, weight=1)

        columns = ("id", "full_name", "dni", "process_type", "status", "notes", "created_at", "updated_at", "created_by")
        self.tree = ttk.Treeview(table_container, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=100)

        self.tree.grid(row=0, column=0, sticky="nsew")
        self.tree.bind("<Double-1>", self.on_double_click)

        scroll_y = ttk.Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll_y.set)
        scroll_y.grid(row=0, column=1, sticky="ns")

        # Footer
        footer = ctk.CTkFrame(self.card, fg_color="transparent")
        footer.grid(row=2, column=0, sticky="ew", padx=20, pady=20)
        ctk.CTkButton(footer, text="Volver", command=self.app.show_main_menu,
                      fg_color="transparent", text_color="gray", hover_color=Colors.SECONDARY, border_width=1, border_color="gray").pack(side="left")


    def clear_filters(self):
        self.name_var.set("")
        self.dni_var.set("")
        self.type_var.set("")
        self.status_var.set("")
        for i in self.tree.get_children():
            self.tree.delete(i)

    def search(self):
        try:
            rows = self.db.search_verifications(
                full_name=self.name_var.get().strip() or None,
                dni=self.dni_var.get().strip() or None,
                process_type=self.type_var.get(),
                status=self.status_var.get(),
            )
            for i in self.tree.get_children():
                self.tree.delete(i)
            for r in rows:
                self.tree.insert("", "end", values=(
                    r["id"], r["full_name"], r["dni"], r["process_type"], r["status"], r["notes"], r["created_at"], r["updated_at"], r["created_by"]
                ))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo buscar: {e}")

    def on_double_click(self, event):
        # Abrir en el formulario para edición
        item = self.tree.selection()
        if not item:
            return
        values = self.tree.item(item[0], "values")
        vid = int(values[0])
        self.app.open_verification_form(vid)
