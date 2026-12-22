import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from becasys.styles import Colors, Fonts

class LoginFrame(ctk.CTkFrame):
    """Pantalla de login con validación local."""

    def __init__(self, master, app, db, **kwargs):
        super().__init__(master, fg_color=Colors.BACKGROUND, **kwargs)
        self.app = app
        self.db = db

        # Centering container
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.card = ctk.CTkFrame(self, fg_color="white", corner_radius=15, width=400, height=350)
        self.card.grid(row=0, column=0)
        self.card.grid_propagate(False) # Enforce size

        self.card.grid_columnconfigure(0, weight=1)

        # Header
        ctk.CTkLabel(
            self.card,
            text="Becas y Socios",
            font=Fonts.HEADER,
            text_color=Colors.PRIMARY
        ).grid(row=0, column=0, pady=(40, 5))

        ctk.CTkLabel(
            self.card,
            text="Ingreso al sistema",
            font=Fonts.SMALL,
            text_color="gray"
        ).grid(row=1, column=0, pady=(0, 30))

        # Inputs
        self.username_var = tk.StringVar()
        self.entry_user = ctk.CTkEntry(
            self.card,
            textvariable=self.username_var,
            placeholder_text="Usuario",
            width=280,
            height=40,
            font=Fonts.BODY
        )
        self.entry_user.grid(row=2, column=0, pady=10)

        self.password_var = tk.StringVar()
        self.entry_pass = ctk.CTkEntry(
            self.card,
            textvariable=self.password_var,
            show="*",
            placeholder_text="Contraseña",
            width=280,
            height=40,
            font=Fonts.BODY
        )
        self.entry_pass.grid(row=3, column=0, pady=10)

        # Button
        self.btn_login = ctk.CTkButton(
            self.card,
            text="INGRESAR",
            command=self.do_login,
            width=280,
            height=45,
            font=Fonts.BUTTON,
            fg_color=Colors.PRIMARY,
            hover_color=Colors.PRIMARY_HOVER,
            corner_radius=8
        )
        self.btn_login.grid(row=4, column=0, pady=(20, 0))

    def do_login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        if not username or not password:
            messagebox.showwarning("Validación", "Ingrese usuario y contraseña.")
            return
        ok, user = self.db.validate_login(username, password)
        if ok:
            self.app.set_current_user(user)
            self.app.show_main_menu()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
