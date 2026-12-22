import customtkinter as ctk

class Colors:
    PRIMARY = "#1F538D"  # Institutional Blue
    PRIMARY_HOVER = "#14375E"
    SECONDARY = "#E0E0E0" # Light Grey
    TEXT_MAIN = "#333333"
    TEXT_LIGHT = "#FFFFFF"
    BACKGROUND = "#F5F7FA" # Very light greyish blue
    DANGER = "#C0392B"
    SUCCESS = "#27AE60"

class Fonts:
    HEADER = ("Roboto Medium", 24)
    SUBHEADER = ("Roboto Medium", 18)
    BODY = ("Roboto", 14)
    BUTTON = ("Roboto Medium", 14)
    SMALL = ("Roboto", 12)

import tkinter as tk
from tkinter import ttk

def setup_styles():
    """Configura el tema y apariencia de CustomTkinter y estilos TTK."""
    ctk.set_appearance_mode("Light")  # Modes: "System" (standard), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

    # Configure Treeview style using standard ttk
    style = ttk.Style()
    style.theme_use("clam")

    style.configure("Treeview",
                    background="white",
                    foreground="black",
                    rowheight=30,
                    fieldbackground="white",
                    font=("Roboto", 11))
    style.map("Treeview", background=[("selected", Colors.PRIMARY)], foreground=[("selected", "white")])

    style.configure("Treeview.Heading",
                    background=Colors.SECONDARY,
                    foreground="black",
                    font=("Roboto Medium", 11))
