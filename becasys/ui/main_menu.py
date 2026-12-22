import customtkinter as ctk
from becasys.styles import Colors, Fonts

class MainMenuFrame(ctk.CTkFrame):
    """Menú principal con diseño de panel de control moderno."""

    def __init__(self, master, app, **kwargs):
        super().__init__(master, fg_color=Colors.BACKGROUND, **kwargs)
        self.app = app

        # Layout configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1) # Content area expands

        # --- Header Section ---
        self.header = ctk.CTkFrame(self, fg_color="white", height=80, corner_radius=0)
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_propagate(False) # Fixed height

        self.header.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(
            self.header,
            text="Becas y Socios",
            font=Fonts.HEADER,
            text_color=Colors.PRIMARY
        )
        self.title_label.grid(row=0, column=0, sticky="w", padx=30, pady=20)

        self.subtitle_label = ctk.CTkLabel(
            self.header,
            text="Gestión de Verificaciones",
            font=Fonts.BODY,
            text_color="gray"
        )
        self.subtitle_label.grid(row=0, column=1, sticky="e", padx=30, pady=20)


        # --- Main Content Section (Dashboard Grid) ---
        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.grid(row=1, column=0, sticky="nsew", padx=40, pady=40)

        # Grid layout for buttons (2 columns)
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_columnconfigure(1, weight=1)

        # Section Title
        ctk.CTkLabel(self.content, text="Acciones Rápidas", font=Fonts.SUBHEADER, text_color=Colors.TEXT_MAIN).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 20))

        # Button Style Helper
        def create_menu_button(parent, text, command, row, col, color=Colors.PRIMARY):
            btn = ctk.CTkButton(
                parent,
                text=text,
                command=command,
                font=Fonts.BUTTON,
                height=60,
                fg_color="white",
                text_color=Colors.TEXT_MAIN,
                hover_color=Colors.SECONDARY,
                border_width=2,
                border_color=Colors.SECONDARY,
                corner_radius=10
            )
            btn.grid(row=row, column=col, padx=10, pady=10, sticky="ew")
            return btn

        # Row 1
        create_menu_button(self.content, "Verificación de Becas", self.app.open_verification_form, 1, 0)
        create_menu_button(self.content, "Verificación de Socios", self.app.open_verification_form, 1, 1)

        # Row 2
        create_menu_button(self.content, "Gestión de Socios", self.app.open_socios_gestion, 2, 0)
        create_menu_button(self.content, "Registrar Verificación", self.app.open_verification_form, 2, 1)

        # Row 3
        create_menu_button(self.content, "Buscar Registros", self.app.open_search, 3, 0)

        # Admin Button (Special Style)
        self.admin_btn = ctk.CTkButton(
            self.content,
            text="Administración del Sistema",
            command=self.app.open_admin,
            font=Fonts.BUTTON,
            height=60,
            fg_color=Colors.PRIMARY, # Filled color for admin
            text_color="white",
            hover_color=Colors.PRIMARY_HOVER,
            corner_radius=10
        )
        self.admin_btn.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

        # --- Footer / Bottom Section ---
        self.footer = ctk.CTkFrame(self, fg_color="transparent")
        self.footer.grid(row=2, column=0, sticky="ew", padx=40, pady=20)

        self.logout_btn = ctk.CTkButton(
            self.footer,
            text="Cerrar Sesión",
            command=self.app.logout,
            font=Fonts.SMALL,
            fg_color="transparent",
            text_color=Colors.DANGER,
            hover_color=Colors.SECONDARY,
            border_width=1,
            border_color=Colors.DANGER,
            width=120
        )
        self.logout_btn.pack(side="right")

    def refresh_role(self):
        # Mostrar botón de admin solo para administradores
        is_admin = self.app.current_user and self.app.current_user["role"] == "admin"
        if is_admin:
            self.admin_btn.grid()
        else:
            self.admin_btn.grid_remove()
