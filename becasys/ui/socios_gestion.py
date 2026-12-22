import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import customtkinter as ctk
from becasys.styles import Colors, Fonts

class SociosGestionFrame(ctk.CTkFrame):
    """Ventana 'Gestión de verificaciones' con botón 'Importar Excel'."""

    def __init__(self, master, app, **kwargs):
        super().__init__(master, fg_color=Colors.BACKGROUND, **kwargs)
        self.app = app

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        header = ctk.CTkFrame(self, fg_color="white", height=60, corner_radius=0)
        header.grid(row=0, column=0, sticky="ew")
        ctk.CTkLabel(header, text="Gestión de Socios", font=Fonts.HEADER, text_color=Colors.PRIMARY).pack(side="left", padx=30, pady=15)

        # Content Card
        self.card = ctk.CTkFrame(self, fg_color="white", corner_radius=10)
        self.card.grid(row=1, column=0, padx=30, pady=30, sticky="nsew")
        self.card.grid_columnconfigure(0, weight=1)
        self.card.grid_rowconfigure(1, weight=1)

        # Toolbar
        toolbar = ctk.CTkFrame(self.card, fg_color="transparent")
        toolbar.grid(row=0, column=0, sticky="ew", padx=20, pady=20)

        self.import_btn = ctk.CTkButton(
            toolbar,
            text="Importar Excel",
            command=self.on_import_excel,
            font=Fonts.BUTTON,
            height=40,
            fg_color=Colors.SUCCESS,
            hover_color="#219150"
        )
        self.import_btn.pack(side="left")

        # Table Container
        table_container = ctk.CTkFrame(self.card, fg_color="transparent")
        table_container.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        table_container.grid_columnconfigure(0, weight=1)
        table_container.grid_rowconfigure(0, weight=1)

        self.tree = ttk.Treeview(table_container, show="headings")
        self.tree.grid(row=0, column=0, sticky="nsew")

        scroll_y = ttk.Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x = ttk.Scrollbar(table_container, orient="horizontal", command=self.tree.xview)
        scroll_x.grid(row=1, column=0, sticky="ew")
        self.tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

        # Footer Actions
        footer = ctk.CTkFrame(self.card, fg_color="transparent")
        footer.grid(row=2, column=0, sticky="ew", padx=20, pady=20)

        ctk.CTkButton(footer, text="Volver", command=self.app.show_main_menu,
                      fg_color="transparent", text_color="gray", hover_color=Colors.SECONDARY, border_width=1, border_color="gray").pack(side="left")


    def on_import_excel(self):
        """Manejo del botón 'Importar Excel'."""
        try:
            path = filedialog.askopenfilename(
                parent=self,
                title="Seleccione un archivo Excel",
                filetypes=[("Excel", "*.xlsx")],
            )
            if not path:
                return
            df = self.load_excel(path)
            if df is None or df.empty:
                messagebox.showwarning("Aviso", "El archivo está vacío o no se pudo cargar.")
                return
            self.fill_treeview(df)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo importar: {e}")

    def load_excel(self, path):
        """Carga del archivo Excel con pandas."""
        import pandas as pd
        try:
            df = pd.read_excel(path, engine="openpyxl")
            return df
        except Exception as e:
            raise e

    def fill_treeview(self, df):
        """Población del Treeview con datos del DataFrame."""
        for col in self.tree['columns']:
            self.tree.heading(col, text="")
        self.tree.delete(*self.tree.get_children())

        cols = [str(c) for c in df.columns.tolist()]
        self.tree.configure(columns=cols)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=150, stretch=True)

        for _, row in df.iterrows():
            vals = ["" if pd.isna(v) else str(v) for v in row.tolist()]
            self.tree.insert("", "end", values=vals)
