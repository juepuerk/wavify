import customtkinter as ctk

class Card(ctk.CTkFrame):
    """
    Componente de tarjeta con el estilo definido (Material You).
    """
    def __init__(self, master, title=None, **kwargs):
        super().__init__(
            master, 
            fg_color="#1C1C1E", 
            corner_radius=12, 
            border_width=1,
            border_color="#3C4043",
            **kwargs
        )
        self.grid_columnconfigure(0, weight=1)
        
        if title:
            self.label = ctk.CTkLabel(
                self, 
                text=title, 
                font=("Roboto", 16, "bold"),
                text_color="#E8EAED"
            )
            self.label.grid(row=0, column=0, sticky="w", padx=16, pady=(16, 8))

class StatusChip(ctk.CTkFrame):
    """
    Pequeño indicador de estado con color.
    """
    def __init__(self, master, text, color, **kwargs):
        super().__init__(master, corner_radius=16, fg_color=color, **kwargs)
        self.label = ctk.CTkLabel(
            self, 
            text=text, 
            font=("Roboto", 12, "bold"),
            text_color="#FFFFFF"
        )
        self.label.pack(padx=12, pady=4)

class SectionTitle(ctk.CTkLabel):
    """
    Título de sección con estilo consistente.
    """
    def __init__(self, master, text, **kwargs):
        super().__init__(
            master, 
            text=text, 
            font=("Roboto", 24, "bold"),
            text_color="#E8EAED", 
            **kwargs
        )
