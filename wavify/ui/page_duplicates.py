import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import queue
import os
from ui.components import Card, SectionTitle, StatusChip
from core.scanner import Scanner

class PageDuplicates(ctk.CTkFrame):
    """
    Página para detección y eliminación de duplicados.
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.stop_event = threading.Event()
        self.queue = queue.Queue()
        self.results = {}

        self._init_sidebar()
        self._init_content()

    def _init_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=300, fg_color="transparent")
        sidebar.grid(row=0, column=0, sticky="nsw", padx=(0, 20))
        
        Card(sidebar, title="Duplicados").pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(sidebar, text="Escaneo por MD5.\nSe considera original la ruta\nmás corta.", 
                    font=("Roboto", 12), text_color="#9AA0A6", justify="left").pack(padx=16, pady=(0, 20))

        self.path_entry = ctk.CTkEntry(sidebar, placeholder_text="Carpeta a escanear...", border_width=1, border_color="#3C4043")
        self.path_entry.pack(fill="x", padx=12, pady=10)
        
        ctk.CTkButton(sidebar, text="Seleccionar Carpeta", command=self._pick_dir).pack(fill="x", padx=12, pady=5)

        self.btn_scan = ctk.CTkButton(
            sidebar, text="ESCANEAR", font=("Roboto", 16, "bold"), height=50,
            command=self._start_scan
        )
        self.btn_scan.pack(fill="x", pady=(20, 10))

        self.btn_delete = ctk.CTkButton(
            sidebar, text="ELIMINAR MARCADOS", font=("Roboto", 16, "bold"), height=50,
            fg_color="#EA4335", hover_color="#B22222", state="disabled",
            command=self._delete_marked
        )
        self.btn_delete.pack(fill="x")

    def _init_content(self):
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(row=0, column=1, sticky="nsew")
        content.grid_columnconfigure(0, weight=1)
        content.grid_rowconfigure(2, weight=1)

        SectionTitle(content, "Limpieza de Duplicados").grid(row=0, column=0, sticky="w", pady=(0, 20))

        self.progress_bar = ctk.CTkProgressBar(content, height=8, fg_color="#2C2C2E", progress_color="#4A90E2")
        self.progress_bar.grid(row=1, column=0, sticky="ew", pady=(0, 20))
        self.progress_bar.set(0)

        # Container para resultados
        self.scrollable_frame = ctk.CTkScrollableFrame(content, fg_color="#0F0F0F", border_width=1, border_color="#3C4043")
        self.scrollable_frame.grid(row=2, column=0, sticky="nsew")
        
        self.check_vars = []

    def _pick_dir(self):
        path = filedialog.askdirectory()
        if path:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, path)

    def _start_scan(self):
        path = self.path_entry.get()
        if not path: return

        self.btn_scan.configure(state="disabled")
        self.stop_event.clear()
        
        # Limpiar UI
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.check_vars = []

        thread = threading.Thread(target=self._worker, args=(path,), daemon=True)
        thread.start()
        self.after(100, self._poll_queue)

    def _worker(self, path):
        scanner = Scanner(self.stop_event)
        def progress(curr, total, name):
            self.queue.put(("progress", curr, total, name))
        
        dups = scanner.find_duplicates(path, progress)
        self.queue.put(("done", dups))

    def _poll_queue(self):
        try:
            while True:
                msg = self.queue.get_nowait()
                if msg[0] == "progress":
                    self.progress_bar.set(msg[1] / msg[2])
                elif msg[0] == "done":
                    self.results = msg[1]
                    self._show_results()
                    self.btn_scan.configure(state="normal")
                    return
        except queue.Empty:
            pass
        self.after(100, self._poll_queue)

    def _show_results(self):
        if not self.results:
            ctk.CTkLabel(self.scrollable_frame, text="No se encontraron duplicados.").pack(pady=20)
            return

        self.btn_delete.configure(state="normal")
        
        for h, paths in self.results.items():
            # Ordenar por longitud de ruta (más corta primero = original)
            sorted_paths = sorted(paths, key=lambda x: (len(x), x))
            
            group_frame = ctk.CTkFrame(self.scrollable_frame, fg_color="#1C1C1E", corner_radius=8)
            group_frame.pack(fill="x", pady=5, padx=5)
            
            ctk.CTkLabel(group_frame, text=f"Grupo Hash: {h[:10]}...", font=("Roboto Mono", 11), text_color="#4A90E2").pack(anchor="w", padx=10, pady=5)
            
            for i, p in enumerate(sorted_paths):
                row = ctk.CTkFrame(group_frame, fg_color="transparent")
                row.pack(fill="x", padx=10, pady=2)
                
                if i == 0:
                    ctk.CTkLabel(row, text="🔒", width=30).pack(side="left")
                else:
                    var = tk.BooleanVar()
                    cb = ctk.CTkCheckBox(row, text="", variable=var, width=30)
                    cb.pack(side="left")
                    self.check_vars.append((var, p))
                
                ctk.CTkLabel(row, text=os.path.basename(p), font=("Roboto", 13)).pack(side="left", padx=5)
                ctk.CTkLabel(row, text=os.path.dirname(p), font=("Roboto", 11), text_color="#5F6368").pack(side="right", padx=10)

    def _delete_marked(self):
        to_delete = [p for var, p in self.check_vars if var.get()]
        if not to_delete: return
        
        if messagebox.askyesno("Confirmar", f"¿Eliminar {len(to_delete)} archivos permanentemente?"):
            for p in to_delete:
                try:
                    os.remove(p)
                except Exception as e:
                    print(f"Error eliminando {p}: {e}")
            messagebox.showinfo("Completado", "Archivos eliminados.")
            self._start_scan()
