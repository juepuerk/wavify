import customtkinter as ctk
from ui.components import Card, SectionTitle

class PageSettings(ctk.CTkFrame):
    """
    Página de configuración de la aplicación.
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.grid_columnconfigure(0, weight=1)

        SectionTitle(self, "Ajustes de Wavify").grid(row=0, column=0, sticky="w", pady=(0, 20))

        # Card de Interfaz
        card_ui = Card(self, title="Interfaz y Tema")
        card_ui.grid(row=1, column=0, sticky="ew", pady=(0, 20))
        
        ctk.CTkLabel(card_ui, text="Modo de apariencia", font=("Roboto", 14), text_color="#9AA0A6").pack(anchor="w", padx=16, pady=(10, 0))
        self.mode_sw = ctk.CTkOptionMenu(
            card_ui, 
            values=["Dark", "Light", "System"],
            command=self._change_appearance_mode
        )
        self.mode_sw.pack(anchor="w", padx=16, pady=(5, 16))

        # Card de MusicBrainz
        card_mb = Card(self, title="MusicBrainz API")
        card_mb.grid(row=2, column=0, sticky="ew", pady=(0, 20))
        
        ctk.CTkLabel(card_mb, text="Calidad de carátula (px)", font=("Roboto", 14), text_color="#9AA0A6").pack(anchor="w", padx=16, pady=(10, 0))
        self.cover_size = ctk.CTkSlider(card_mb, from_=250, to=1200, number_of_steps=3)
        self.cover_size.set(250)
        self.cover_size.pack(fill="x", padx=16, pady=(5, 16))

        # Card de Idioma
        card_lang = Card(self, title="Idioma")
        card_lang.grid(row=3, column=0, sticky="ew")
        
        ctk.CTkLabel(card_lang, text="Idioma de la aplicación", font=("Roboto", 14), text_color="#9AA0A6").pack(anchor="w", padx=16, pady=(10, 0))
        self.lang_opt = ctk.CTkOptionMenu(card_lang, values=["Español"])
        self.lang_opt.pack(anchor="w", padx=16, pady=(5, 16))

    def _change_appearance_mode(self, new_mode):
        ctk.set_appearance_mode(new_mode)
