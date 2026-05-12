import customtkinter as ctk
from typing import Callable

class Sidebar(ctk.CTkFrame):
    """
    Barra lateral de navegación.
    """
    def __init__(self, master, on_navigate: Callable, **kwargs):
        super().__init__(master, corner_radius=0, fg_color="#1C1C1E", width=220, **kwargs)
        self.on_navigate = on_navigate
        
        self.grid_rowconfigure(4, weight=1)

        # Logo / Título
        self.logo_label = ctk.CTkLabel(
            self, 
            text="Wavify", 
            font=("Roboto", 28, "bold"),
            text_color="#4A90E2"
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(40, 40))

        # Botones de navegación
        self.btn_organize = self._create_nav_btn("▣  Organizar", "organize", 1)
        self.btn_duplicates = self._create_nav_btn("⊞  Duplicados", "duplicates", 2)
        self.btn_settings = self._create_nav_btn("⚙  Ajustes", "settings", 3)

        # Versión en el footer
        self.version_label = ctk.CTkLabel(
            self, 
            text="v1.0.0", 
            font=("Roboto", 12),
            text_color="#5F6368"
        )
        self.version_label.grid(row=5, column=0, pady=20)

        self._active_button = self.btn_organize
        self._set_active_style(self.btn_organize)

    def _create_nav_btn(self, text, page_id, row):
        btn = ctk.CTkButton(
            self, 
            text=text, 
            font=("Roboto", 15, "medium"),
            anchor="w",
            corner_radius=12,
            height=45,
            fg_color="transparent",
            text_color="#9AA0A6",
            hover_color="#1A3A5C",
            command=lambda: self._handle_click(page_id, btn)
        )
        btn.grid(row=row, column=0, padx=12, pady=4, sticky="ew")
        return btn

    def _handle_click(self, page_id, button):
        if self._active_button:
            self._set_inactive_style(self._active_button)
        
        self._active_button = button
        self._set_active_style(button)
        self.on_navigate(page_id)

    def _set_active_style(self, button):
        button.configure(
            fg_color="#1A3A5C", 
            text_color="#4A90E2"
        )

    def _set_inactive_style(self, button):
        button.configure(
            fg_color="transparent", 
            text_color="#9AA0A6"
        )
