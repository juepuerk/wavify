import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import queue
from ui.components import Card, SectionTitle, StatusChip
from core.organizer import Organizer

class PageOrganize(ctk.CTkFrame):
    """
    Página principal de organización de bibliotecas.
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.organizer = None
        self.stop_event = threading.Event()
        self.queue = queue.Queue()

        self._init_sidebar()
        self._init_content()

    def _init_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=300, fg_color="transparent")
        sidebar.grid(row=0, column=0, sticky="nsw", padx=(0, 20))
        
        # Card de Directorios
        card_dirs = Card(sidebar, title="Carpetas")
        card_dirs.pack(fill="x", pady=(0, 20))
        
        self.path_src = self._create_dir_picker(card_dirs, "Origen", 1)
        self.path_dest = self._create_dir_picker(card_dirs, "Destino", 2)

        # Card de Opciones
        card_opts = Card(sidebar, title="Opciones")
        card_opts.pack(fill="x")

        self.opt_mb = self._create_switch(card_opts, "Buscar metadata online", True)
        self.opt_covers = self._create_switch(card_opts, "Descargar covers", True)
        self.opt_org = self._create_switch(card_opts, "Organizar en carpetas", True)
        self.opt_year = self._create_switch(card_opts, "Subcarpetas por año", False)
        self.opt_conv = self._create_switch(card_opts, "Convertir WAV → FLAC", True)
        self.opt_move = self._create_switch(card_opts, "Mover archivos", False, color="#EA4335")

        # Botones de Acción
        self.btn_start = ctk.CTkButton(
            sidebar, 
            text="INICIAR PROCESO", 
            font=("Roboto", 16, "bold"),
            height=50,
            fg_color="#4A90E2",
            hover_color="#1A3A5C",
            command=self._start_process
        )
        self.btn_start.pack(fill="x", pady=(20, 10))

        self.btn_stop = ctk.CTkButton(
            sidebar, 
            text="DETENER", 
            font=("Roboto", 16, "bold"),
            height=50,
            fg_color="#2C2C2E",
            hover_color="#EA4335",
            state="disabled",
            command=self._stop_process
        )
        self.btn_stop.pack(fill="x")

    def _init_content(self):
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(row=0, column=1, sticky="nsew")
        content.grid_columnconfigure(0, weight=1)
        content.grid_rowconfigure(1, weight=1)

        SectionTitle(content, "Organizar Biblioteca").grid(row=0, column=0, sticky="w", pady=(0, 20))

        # Progress y Status
        self.status_label = ctk.CTkLabel(content, text="Listo para comenzar", font=("Roboto", 14), text_color="#9AA0A6")
        self.status_label.grid(row=1, column=0, sticky="sw", pady=(0, 5))
        
        self.progress_bar = ctk.CTkProgressBar(content, height=10, fg_color="#2C2C2E", progress_color="#4A90E2")
        self.progress_bar.grid(row=2, column=0, sticky="ew", pady=(0, 20))
        self.progress_bar.set(0)

        # Log de actividad (Textbox como tabla simple)
        self.log_view = ctk.CTkTextbox(
            content, 
            fg_color="#1C1C1E", 
            border_width=1, 
            border_color="#3C4043",
            font=("Roboto Mono", 12),
            text_color="#E8EAED"
        )
        self.log_view.grid(row=3, column=0, sticky="nsew")
        self.log_view.configure(state="disabled")

        # Stats Footer
        self.footer = ctk.CTkFrame(content, fg_color="transparent", height=40)
        self.footer.grid(row=4, column=0, sticky="ew", pady=(20, 0))
        
        self.stat_proc = self._create_stat_chip(self.footer, "Procesados: 0", "#34A853")
        self.stat_conv = self._create_stat_chip(self.footer, "Convertidos: 0", "#4A90E2")
        self.stat_err = self._create_stat_chip(self.footer, "Errores: 0", "#EA4335")

    def _create_dir_picker(self, master, label, row):
        ctk.CTkLabel(master, text=label, font=("Roboto", 13), text_color="#9AA0A6").grid(row=row*2-1, column=0, sticky="w", padx=16, pady=(10, 0))
        frame = ctk.CTkFrame(master, fg_color="transparent")
        frame.grid(row=row*2, column=0, sticky="ew", padx=12, pady=(0, 10))
        frame.grid_columnconfigure(0, weight=1)
        
        entry = ctk.CTkEntry(frame, placeholder_text="Seleccionar carpeta...", border_width=1, border_color="#3C4043", fg_color="#0F0F0F")
        entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        
        btn = ctk.CTkButton(frame, text="...", width=40, command=lambda: self._pick_dir(entry))
        btn.grid(row=0, column=1)
        return entry

    def _create_switch(self, master, text, default, color="#4A90E2"):
        sw = ctk.CTkSwitch(master, text=text, font=("Roboto", 13), progress_color=color)
        sw.pack(anchor="w", padx=16, pady=8)
        if default: sw.select()
        return sw

    def _create_stat_chip(self, master, text, color):
        chip = StatusChip(master, text=text, color=color)
        chip.pack(side="left", padx=(0, 10))
        return chip

    def _pick_dir(self, entry):
        path = filedialog.askdirectory()
        if path:
            entry.delete(0, tk.END)
            entry.insert(0, path)

    def _log(self, message):
        self.log_view.configure(state="normal")
        self.log_view.insert("end", f"[{threading.current_thread().name}] {message}\n")
        self.log_view.see("end")
        self.log_view.configure(state="disabled")

    def _start_process(self):
        source = self.path_src.get()
        dest = self.path_dest.get()
        
        if not source or not dest:
            messagebox.showwarning("Faltan datos", "Por favor selecciona carpeta de origen y destino.")
            return

        options = {
            'fetch_metadata': self.opt_mb.get(),
            'download_covers': self.opt_covers.get(),
            'organize_folders': self.opt_org.get(),
            'use_year_folders': self.opt_year.get(),
            'convert_wav': self.opt_conv.get(),
            'move_files': self.opt_move.get()
        }

        self.btn_start.configure(state="disabled")
        self.btn_stop.configure(state="normal")
        self.stop_event.clear()
        
        self.organizer = Organizer(self.stop_event)
        
        thread = threading.Thread(
            target=self._worker, 
            args=(source, dest, options), 
            daemon=True,
            name="Worker"
        )
        thread.start()
        self.after(100, self._poll_queue)

    def _worker(self, source, dest, options):
        def progress(current, total, msg):
            self.queue.put(("progress", current, total, msg))

        stats = self.organizer.process_library(source, dest, options, progress)
        self.queue.put(("done", stats))

    def _poll_queue(self):
        try:
            while True:
                msg = self.queue.get_nowait()
                if msg[0] == "progress":
                    _, curr, total, m = msg
                    self.progress_bar.set(curr / total)
                    self.status_label.configure(text=f"{m} ({curr}/{total})")
                    self._log(m)
                elif msg[0] == "done":
                    stats = msg[1]
                    self._log("--- Proceso finalizado ---")
                    self.stat_proc.label.configure(text=f"Procesados: {stats['processed']}")
                    self.stat_conv.label.configure(text=f"Convertidos: {stats['converted']}")
                    self.stat_err.label.configure(text=f"Errores: {stats['errors']}")
                    self.btn_start.configure(state="normal")
                    self.btn_stop.configure(state="disabled")
                    return
        except queue.Empty:
            pass
        
        if not self.stop_event.is_set():
            self.after(100, self._poll_queue)

    def _stop_process(self):
        self.stop_event.set()
        self._log("!!! Cancelando proceso...")
        self.btn_stop.configure(state="disabled")
