import tkinter as tk
from tkinter import ttk
import customtkinter as ctk

from becasys.database import Database
from becasys.styles import setup_styles, Colors
from becasys.ui.login import LoginFrame
from becasys.ui.main_menu import MainMenuFrame
from becasys.ui.verification_form import VerificationFormFrame
from becasys.ui.socios_gestion import SociosGestionFrame
from becasys.ui.search import SearchFrame
from becasys.ui.admin import AdminFrame


class BecasApp(ctk.CTk):
    """Aplicación principal CustomTkinter para gestión de verificaciones."""

    def __init__(self) -> None:
        super().__init__()
        setup_styles()

        self.title("Becas y Socios - Gestión de verificaciones")
        self.geometry("1100x750")
        self.minsize(1000, 700)

        # Configure grid layout
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.current_user = None
        self.db = Database()

        # Main container
        self.container = ctk.CTkFrame(self, fg_color=Colors.BACKGROUND)
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        self._create_frames()
        self.show_login()

    def _create_frames(self):
        # Crear todas las pantallas
        # Note: We pass self.container as master.
        # Ideally all frames should be converted to CTkFrame for best visual consistency.

        self.frames["login"] = LoginFrame(self.container, self, self.db)
        self.frames["menu"] = MainMenuFrame(self.container, self)
        self.frames["form"] = VerificationFormFrame(self.container, self, self.db)
        self.frames["socios"] = SociosGestionFrame(self.container, self)
        self.frames["search"] = SearchFrame(self.container, self, self.db)
        self.frames["admin"] = AdminFrame(self.container, self, self.db)

        for f in self.frames.values():
            f.grid(row=0, column=0, sticky="nsew")

    def _show(self, name: str):
        # Using grid for switching frames in CTk is often cleaner,
        # or we can use tkraise() if they are all grid'ed to the same spot.
        # Here we just raise the one we want.
        frame = self.frames[name]
        frame.tkraise()

    def set_current_user(self, row):
        self.current_user = row

    def show_login(self):
        self._show("login")

    def show_main_menu(self):
        self.frames["menu"].refresh_role()
        self._show("menu")

    def open_verification_form(self, edit_id: int | None = None):
        if edit_id:
            self.frames["form"].load_for_edit(edit_id)
        else:
            self.frames["form"].clear_form()
        self._show("form")

    def open_search(self):
        self._show("search")

    def open_socios_gestion(self):
        self._show("socios")

    def open_admin(self):
        if not self.current_user or self.current_user["role"] != "admin":
            return
        self.frames["admin"].refresh_users()
        self._show("admin")

    def logout(self):
        self.current_user = None
        self.show_login()


def main():
    app = BecasApp()
    app.mainloop()


if __name__ == "__main__":
    main()
