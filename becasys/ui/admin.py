import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import customtkinter as ctk
from becasys.styles import Colors, Fonts

class AdminFrame(ctk.CTkFrame):
    """Pantalla de administración de usuarios y exportación."""

    def __init__(self, master, app, db, **kwargs):
        super().__init__(master, fg_color=Colors.BACKGROUND, **kwargs)
        self.app = app
        self.db = db

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        header = ctk.CTkFrame(self, fg_color="white", height=60, corner_radius=0)
        header.grid(row=0, column=0, sticky="ew")
        ctk.CTkLabel(header, text="Administración del Sistema", font=Fonts.HEADER, text_color=Colors.PRIMARY).pack(side="left", padx=30, pady=15)

        # Content Card
        self.card = ctk.CTkFrame(self, fg_color="white", corner_radius=10)
        self.card.grid(row=1, column=0, padx=30, pady=30, sticky="nsew")
        self.card.grid_columnconfigure(0, weight=1)
        self.card.grid_rowconfigure(2, weight=1) # Table expands

        # --- User Management Form ---
        form_frame = ctk.CTkFrame(self.card, fg_color=Colors.BACKGROUND, corner_radius=8)
        form_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=20)

        ctk.CTkLabel(form_frame, text="Gestión de Usuarios", font=Fonts.SUBHEADER, text_color=Colors.TEXT_MAIN).grid(row=0, column=0, columnspan=4, sticky="w", padx=15, pady=(15, 10))

        # Inputs
        ctk.CTkLabel(form_frame, text="Usuario:", font=Fonts.BODY).grid(row=1, column=0, sticky="e", padx=10, pady=10)
        self.username_var = tk.StringVar()
        ctk.CTkEntry(form_frame, textvariable=self.username_var, width=200).grid(row=1, column=1, sticky="w", padx=10, pady=10)

        ctk.CTkLabel(form_frame, text="Contraseña:", font=Fonts.BODY).grid(row=1, column=2, sticky="e", padx=10, pady=10)
        self.password_var = tk.StringVar()
        ctk.CTkEntry(form_frame, textvariable=self.password_var, show="*", width=200).grid(row=1, column=3, sticky="w", padx=10, pady=10)

        ctk.CTkLabel(form_frame, text="Rol:", font=Fonts.BODY).grid(row=2, column=0, sticky="e", padx=10, pady=10)
        self.role_var = tk.StringVar(value="becaria")
        ctk.CTkComboBox(form_frame, variable=self.role_var, values=["becaria", "admin"], state="readonly", width=200).grid(row=2, column=1, sticky="w", padx=10, pady=10)

        # Form Actions
        actions_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        actions_frame.grid(row=2, column=2, columnspan=2, sticky="e", padx=10, pady=10)

        ctk.CTkButton(actions_frame, text="Crear Usuario", command=self.create_user,
                      fg_color=Colors.SUCCESS, hover_color="#219150").pack(side="left", padx=5)

        ctk.CTkButton(actions_frame, text="Resetear Contraseña", command=self.reset_password,
                      fg_color=Colors.SECONDARY, text_color="black", hover_color="gray").pack(side="left", padx=5)


        # --- User List ---
        ctk.CTkLabel(self.card, text="Usuarios Registrados", font=Fonts.SUBHEADER, text_color=Colors.TEXT_MAIN).grid(row=1, column=0, sticky="w", padx=20, pady=(10, 5))

        table_container = ctk.CTkFrame(self.card, fg_color="transparent")
        table_container.grid(row=2, column=0, sticky="nsew", padx=20, pady=10)
        table_container.grid_columnconfigure(0, weight=1)
        table_container.grid_rowconfigure(0, weight=1)

        columns = ("id", "username", "role", "created_at")
        self.tree = ttk.Treeview(table_container, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=150)
        self.tree.grid(row=0, column=0, sticky="nsew")

        scroll_y = ttk.Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll_y.set)
        scroll_y.grid(row=0, column=1, sticky="ns")

        # --- Footer Actions ---
        footer = ctk.CTkFrame(self.card, fg_color="transparent")
        footer.grid(row=3, column=0, sticky="ew", padx=20, pady=20)

        ctk.CTkButton(footer, text="Volver", command=self.app.show_main_menu,
                      fg_color="transparent", text_color="gray", hover_color=Colors.SECONDARY, border_width=1, border_color="gray").pack(side="left")

        ctk.CTkButton(footer, text="Exportar CSV", command=self.export_csv,
                      fg_color=Colors.PRIMARY, hover_color=Colors.PRIMARY_HOVER).pack(side="right", padx=10)

        ctk.CTkButton(footer, text="Eliminar Seleccionado", command=self.delete_selected,
                      fg_color=Colors.DANGER, hover_color="#A93226").pack(side="right", padx=10)

        self.refresh_users()

    def refresh_users(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for r in self.db.list_users():
            self.tree.insert("", "end", values=(r["id"], r["username"], r["role"], r["created_at"]))

    def create_user(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        role = self.role_var.get().strip()
        if not username or not password or not role:
            messagebox.showwarning("Validación", "Complete usuario, contraseña y rol.")
            return
        try:
            self.db.create_user(username, password, role)
            messagebox.showinfo("OK", "Usuario creado.")
            self.refresh_users()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo crear: {e}")

    def reset_password(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        if not username or not password:
            messagebox.showwarning("Validación", "Ingrese usuario y nueva contraseña.")
            return
        try:
            self.db.reset_password(username, password)
            messagebox.showinfo("OK", "Contraseña actualizada.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar: {e}")

    def delete_selected(self):
        sel = self.tree.selection()
        if not sel:
            return
        values = self.tree.item(sel[0], "values")
        username = values[1]
        if username == "admin":
            messagebox.showwarning("Validación", "No se puede eliminar el administrador por defecto.")
            return
        if messagebox.askyesno("Confirmar", f"¿Eliminar usuario '{username}'?"):
            try:
                self.db.delete_user(username)
                self.refresh_users()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar: {e}")

    def export_csv(self):
        try:
            path = filedialog.asksaveasfilename(
                parent=self,
                title="Exportar verificaciones",
                defaultextension=".csv",
                filetypes=[("CSV", "*.csv")]
            )
            if not path:
                return
            self.db.export_csv(path)
            messagebox.showinfo("OK", "Exportación exitosa.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo exportar: {e}")
