import customtkinter as ctk
from ui.sidebar import Sidebar
from ui.page_organize import PageOrganize
from ui.page_duplicates import PageDuplicates
from ui.page_settings import PageSettings

# === main.py ===
# Wavify v1.0 · Music Organizer App · PatoLógico Estudio

class WavifyApp(ctk.CTk):
    """
    Ventana principal de la aplicación Wavify.
    """
    def __init__(self):
        super().__init__()

        # Configuración de ventana
        self.title("Wavify · Organizador de Música")
        self.geometry("1100x700")
        self.minsize(900, 600)

        # Tema base
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Layout principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = Sidebar(self, on_navigate=self._navigate)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # Contenedor de páginas
        self.pages_container = ctk.CTkFrame(self, fg_color="#0F0F0F", corner_radius=0)
        self.pages_container.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)
        self.pages_container.grid_columnconfigure(0, weight=1)
        self.pages_container.grid_rowconfigure(0, weight=1)

        # Inicialización de páginas
        self.pages = {
            "organize": PageOrganize(self.pages_container),
            "duplicates": PageDuplicates(self.pages_container),
            "settings": PageSettings(self.pages_container)
        }

        # Mostrar página inicial
        self._navigate("organize")

    def _navigate(self, page_id):
        """
        Intercambia la página visible en el contenedor principal.
        """
        for page in self.pages.values():
            page.grid_forget()
        
        active_page = self.pages.get(page_id)
        if active_page:
            active_page.grid(row=0, column=0, sticky="nsew")

if __name__ == "__main__":
    app = WavifyApp()
    app.mainloop()
