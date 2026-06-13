import tkinter as tk
from tkinter import messagebox
import time
import random
import base64
import os

class SimuladorOSI_UNEMI_Final:
    def __init__(self, root):
        self.root = root
        self.root.title("SISTEMA DE COMUNICACIÓN DE DATOS - UNEMI 2026")
        self.root.geometry("1500x800")
        self.root.resizable(True, True)
        
        # --- CONTROL DE TEMAS ---
        self.tema_actual = "oscuro"
        
        # Nueva paleta de colores basada fielmente en tus dos imágenes fijando contrastes altos
        self.temas = {
            "oscuro": {
                "bg_warm": "#1A252C",           # Azul/Gris oscuro profundo de fondo
                "bg_header": "#3D444B",         # Pizarra oscuro (Imagen 2)
                "bg_container": "#242D35",      # Contenedores intermedios integrados
                "text_gold": "#098698",         # Turquesa/Cian vivo destacado (Imagen 2)
                "color_monitor": "#11161B",     # Fondo casi negro para la consola del monitor
                "color_activo": "#164046",      # Turquesa brillante para el nodo activo
                "text_main": "#D9D4D1",         # Gris arena muy claro para legibilidad (Imagen 2)
                "text_sub": "#AEC0C2",          # Gris azulado claro para subtítulos (Imagen 2)
                "text_alert": "#098698",        # Turquesa para alertas
                "text_monitor_a": "#AEC0C2",    # Emisor claro
                "text_monitor_b": "#098698",    # Receptor cian
                "bg_entry": "#3D444B",          # Entrada combinada con el header
                "bg_info": "#3D444B",           # Fondo del banner inferior
                "bg_btn_tema": "#505A63",       # Gris intermedio para el botón (Imagen 2)
                "fg_btn_tema": "#ffffff"
            },
            "claro": {
                "bg_warm": "#D9D4D1",           # Arena pálido (Imagen 2)
                "bg_header": "#BAB1AD",         # Gris tierra suave para encabezado (Imagen 2)
                "bg_container": "#ffffff",      # Blanco puro para limpieza visual
                "text_gold": "#098698",         # Turquesa para resaltar títulos (Imagen 2)
                "color_monitor": "#AEC0C2",     # Fondo gris azulado para monitores (Imagen 2)
                "color_activo": "#3D444B",      # Gris oscuro para destacar la animación activa
                "text_main": "#3D444B",         # Pizarra oscuro para textos ultra legibles (Imagen 2)
                "text_sub": "#505A63",          # Gris madera para texto secundario (Imagen 2)
                "text_alert": "#098698",        # Turquesa destacado
                "text_monitor_a": "#3D444B",    # Texto oscuro emisor
                "text_monitor_b": "#11161B",    # Texto oscuro receptor
                "bg_entry": "#ffffff",          # Caja blanca de entrada
                "bg_info": "#BAB1AD",           # Banner inferior a juego con el header
                "bg_btn_tema": "#3D444B",       # Botón oscuro para contraste
                "fg_btn_tema": "#ffffff"
            }
        }
        
        # Cargar variables del tema por defecto
        self.actualizar_variables_tema()
        
        self.root.configure(bg=self.bg_warm)

        # --- ENCABEZADO INSTITUCIONAL ---
        self.header_frame = tk.Frame(root, bg=self.bg_header, bd=1, relief=tk.RAISED)
        self.header_frame.pack(fill=tk.X, ipady=8)
        
        self.header_frame.columnconfigure(0, weight=1)
        self.header_frame.columnconfigure(1, weight=0)
        
        self.titulos_frame = tk.Frame(self.header_frame, bg=self.bg_header)
        self.titulos_frame.grid(row=0, column=0, sticky="nsew", padx=(180, 0))
        
        self.lbl_uni = tk.Label(self.titulos_frame, text="\nUNIVERSIDAD ESTATAL DE MILAGRO", font=("Helvetica", 24, "bold"), bg=self.bg_header, fg=self.text_gold)
        self.lbl_uni.pack(anchor="center", pady=(6, 2))
        self.lbl_fac = tk.Label(self.titulos_frame, text="FACULTAD DE CIENCIAS E INGENIERÍA - TECNOLOGÍAS DE LA INFORMACIÓN", font=("Helvetica", 16), bg=self.bg_header, fg=self.text_main)
        self.lbl_fac.pack(anchor="center", pady=1)
        self.lbl_grp = tk.Label(self.titulos_frame, text="MODALIDAD EN LÍNEA - GRUPO D", font=("Helvetica", 10, "bold", "italic"), bg=self.bg_header, fg=self.text_alert)
        self.lbl_grp.pack(anchor="center", pady=1)

        self.integrantes_frame = tk.Frame(self.header_frame, bg=self.bg_header)
        self.integrantes_frame.grid(row=0, column=1, sticky="e", padx=40)
        
        self.lbl_integ_titulo = tk.Label(self.integrantes_frame, text="\nINTEGRANTES:", font=("Helvetica", 10, "bold"), bg=self.bg_header, fg=self.text_gold)
        self.lbl_integ_titulo.pack(anchor="w", pady=(4, 2))
        
        integrantes_texto = (
            "• Gomez Gomez Angel Eduardo\n"
            "• Jaime Vera Arelys Dayana\n"
            "• Medina Silva Samuel Sebastian\n"
            "• Pacheco Lamilla Jonathan Gabriel\n"
            "• Pontón Peña Priscila Indira\n"
            "• Remache Jimenez Diego Javier\n"
            "• Zerna Rodriguez Jeanpierre Adrian"
        )
        self.lbl_integ_lista = tk.Label(self.integrantes_frame, text=integrantes_texto, font=("Consolas", 9), bg=self.bg_header, fg=self.text_main, justify=tk.LEFT)
        self.lbl_integ_lista.pack(anchor="w")

        # --- PANEL DE CONTROL ---
        self.panel = tk.Frame(root, bg=self.bg_warm)
        self.panel.pack(pady=15)
        
        self.entrada_frame = tk.Frame(self.panel, bg=self.bg_warm)
        self.entrada_frame.pack(pady=(0, 20))
        
        self.lbl_escribir = tk.Label(self.entrada_frame, text="Escribir texto:", font=("Arial", 12, "bold"), bg=self.bg_warm, fg=self.text_main)
        self.lbl_escribir.grid(row=0, column=0, padx=(0, 10))
        
        self.entrada = tk.Entry(self.entrada_frame, width=65, font=("Arial", 12), justify="center", bg=self.bg_entry, fg=self.text_main, insertbackground=self.text_main, bd=2, relief=tk.SUNKEN)
        self.entrada.grid(row=0, column=1)

        self.botones_frame = tk.Frame(self.panel, bg=self.bg_warm)
        self.botones_frame.pack()

        # Botones adaptados con la paleta Cian/Turquesa (#098698) y Pizarra (#3D444B)
        self.btn_enviar = tk.Button(self.botones_frame, text="🚀 ENVIAR TRÁFICO", command=self.transmitir, bg="#098698", fg="white", width=20, height=1, font=("Arial", 12, "bold"), pady=8, cursor="hand2", relief=tk.GROOVE)
        self.btn_enviar.pack(side=tk.LEFT, padx=12)

        self.btn_reiniciar = tk.Button(self.botones_frame, text="🔄 REINICIAR", command=self.resetear, bg="#505A63", fg="white", width=20, height=1, font=("Arial", 12, "bold"), pady=8, cursor="hand2", relief=tk.GROOVE)
        self.btn_reiniciar.pack(side=tk.LEFT, padx=12)

        # --- BANNER DE NOTA TÉCNICA ---
        self.info_frame = tk.Frame(root, bg=self.bg_info, bd=1, relief=tk.SOLID)
        self.info_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=40, pady=(5, 15))
        
        nota_text = ("NOTA TÉCNICA: El modelo OSI se lee del 7 al 1 (Emisor) porque describe el proceso de envío "
                     "desde la aplicación hasta el medio físico. En el Receptor se lee del 1 al 7 para reconstruir los datos.")
        self.lbl_nota = tk.Label(self.info_frame, text=nota_text, wraplength=1100, font=("Arial", 10, "italic"), bg=self.bg_info, fg=self.text_main)
        self.lbl_nota.pack(pady=8)

        # --- BOTÓN CAMBIAR TEMA ---
        self.btn_tema = tk.Button(self.info_frame, text="🌓 Cambiar Tema", command=self.cambiar_tema, bg=self.bg_btn_tema, fg=self.fg_btn_tema, font=("Arial", 9, "bold"), padx=10, pady=4, cursor="hand2", bd=1, relief=tk.RAISED)
        self.btn_tema.place(relx=0.99, rely=0.5, anchor="e")

        # --- CONTENEDOR PRINCIPAL ---
        self.workspace = tk.Frame(root, bg=self.bg_warm)
        self.workspace.pack(fill=tk.BOTH, expand=True, padx=20, pady=(15, 5))
        self.workspace.columnconfigure(0, weight=4)
        self.workspace.columnconfigure(1, weight=1)
        self.workspace.columnconfigure(2, weight=4)

        # --- CONFIGURACIÓN DE COLORES MARINOS EXTRAÍDOS DE LA PALETA (Imagen 1 y 2 combinadas) ---
        self.nombres_a = ["APL", "PRE", "SES", "TRA", "RED", "ENL", "FIS"]
        self.nombres_b = ["FIS", "ENL", "RED", "TRA", "SES", "PRE", "APL"]
        self.colores_capas = {
             "APL": "#D9D4D1", "PRE": "#BAB1AD", "SES": "#AEC0C2", 
             "TRA": "#198797", "RED": "#626C75", "ENL": "#4F5D6B", "FIS": "#37536F"
        }

        # ================= TERMINAL EMISOR (IZQUIERDA) =================
        self.panel_emisor = tk.Frame(self.workspace, bg=self.bg_container, bd=1, relief=tk.RAISED, padx=10, pady=10)
        self.panel_emisor.grid(row=0, column=0, sticky="nsew", padx=8)
        
        self.canvas_a = tk.Canvas(self.panel_emisor, width=490, height=100, bg=self.bg_container, highlightthickness=0)
        self.canvas_a.pack(pady=5)
        
        self.lbl_term_a = tk.Label(self.panel_emisor, text="TERMINAL EMISOR (ENCAPSULAMIENTO)", bg=self.bg_container, fg=self.text_gold, font=("Arial", 10, "bold"))
        self.lbl_term_a.pack(pady=2)
        
        self.monitor_a = tk.Text(self.panel_emisor, width=30, height=15, bg=self.color_monitor, fg=self.text_monitor_a, font=("Consolas", 10), bd=8, relief=tk.RIDGE, padx=8, pady=8)
        self.monitor_a.pack(fill=tk.BOTH, expand=True)
        self.base_monitor_a_frames = self.crear_base_monitor(self.panel_emisor)

        # ================= CANAL CENTRAL =================
        self.panel_canal = tk.Frame(self.workspace, bg=self.bg_warm)
        self.panel_canal.grid(row=0, column=1, sticky="nsew")
        
        self.canvas_canal = tk.Canvas(self.panel_canal, width=400, height=300, bg=self.bg_warm, highlightthickness=0)
        self.canvas_canal.pack(pady=(90, 0))

        self.color_flecha_base = "#098698"
        self.flecha = self.canvas_canal.create_line(60, 15, 340, 15, arrow=tk.LAST, width=10, fill=self.color_flecha_base)

        if os.path.exists("conectar.png"):
            try:
                self.img_original = tk.PhotoImage(file="conectar.png")
                self.img_conectar = self.img_original.subsample(2, 2) 
                self.canvas_canal.create_image(200, 190, image=self.img_conectar)
            except Exception:
                self.dibujar_canal_alternativo()
        else:
            self.dibujar_canal_alternativo()
            
        self.lbl_canal = tk.Label(self.panel_canal, text="\nCANAL FÍSICO\nM/M/1", bg=self.bg_warm, fg=self.text_main, font=("Arial", 9, "italic"))
        self.lbl_canal.pack(pady=2)

        # ================= TERMINAL RECEPTOR (DERECHA) =================
        self.panel_receptor = tk.Frame(self.workspace, bg=self.bg_container, bd=1, relief=tk.RAISED, padx=10, pady=10)
        self.panel_receptor.grid(row=0, column=2, sticky="nsew", padx=8)
        
        self.canvas_b = tk.Canvas(self.panel_receptor, width=490, height=100, bg=self.bg_container, highlightthickness=0)
        self.canvas_b.pack(pady=5)
        
        self.lbl_term_b = tk.Label(self.panel_receptor, text="TERMINAL RECEPTOR (DESENCAPSULAMIENTO)", bg=self.bg_container, fg=self.text_gold, font=("Arial", 10, "bold"))
        self.lbl_term_b.pack(pady=2)
        
        self.monitor_b = tk.Text(self.panel_receptor, width=30, height=15, bg=self.color_monitor, fg=self.text_monitor_b, font=("Consolas", 10), bd=8, relief=tk.RIDGE, padx=8, pady=8)
        self.monitor_b.pack(fill=tk.BOTH, expand=True)
        self.base_monitor_b_frames = self.crear_base_monitor(self.panel_receptor)

        self.rects_a = []
        self.rects_b = []
        self._dibujar_nodos_estilizados()

    def actualizar_variables_tema(self):
        t = self.temas[self.tema_actual]
        self.bg_warm = t["bg_warm"]
        self.bg_header = t["bg_header"]
        self.bg_container = t["bg_container"]
        self.text_gold = t["text_gold"]
        self.color_monitor = t["color_monitor"]
        self.color_activo = t["color_activo"]
        self.text_main = t["text_main"]
        self.text_sub = t["text_sub"]
        self.text_alert = t["text_alert"]
        self.text_monitor_a = t["text_monitor_a"]
        self.text_monitor_b = t["text_monitor_b"]
        self.bg_entry = t["bg_entry"]
        self.bg_info = t["bg_info"]
        self.bg_btn_tema = t["bg_btn_tema"]
        self.fg_btn_tema = t["fg_btn_tema"]

    def cambiar_tema(self):
        self.tema_actual = "claro" if self.tema_actual == "oscuro" else "oscuro"
        self.actualizar_variables_tema()
        
        self.root.configure(bg=self.bg_warm)
        self.header_frame.configure(bg=self.bg_header)
        self.titulos_frame.configure(bg=self.bg_header)
        self.integrantes_frame.configure(bg=self.bg_header)
        self.panel.configure(bg=self.bg_warm)
        self.entrada_frame.configure(bg=self.bg_warm)
        self.botones_frame.configure(bg=self.bg_warm)
        self.info_frame.configure(bg=self.bg_info)
        self.workspace.configure(bg=self.bg_warm)
        self.panel_emisor.configure(bg=self.bg_container)
        self.panel_canal.configure(bg=self.bg_warm)
        self.panel_receptor.configure(bg=self.bg_container)
        
        self.lbl_uni.configure(bg=self.bg_header, fg=self.text_gold)
        self.lbl_fac.configure(bg=self.bg_header, fg=self.text_main)
        self.lbl_grp.configure(bg=self.bg_header, fg=self.text_alert)
        self.lbl_integ_titulo.configure(bg=self.bg_header, fg=self.text_gold)
        self.lbl_integ_lista.configure(bg=self.bg_header, fg=self.text_main)
        self.lbl_escribir.configure(bg=self.bg_warm, fg=self.text_main)
        self.lbl_nota.configure(bg=self.bg_info, fg=self.text_main)
        self.lbl_canal.configure(bg=self.bg_warm, fg=self.text_main)
        self.lbl_term_a.configure(bg=self.bg_container, fg=self.text_gold)
        self.lbl_term_b.configure(bg=self.bg_container, fg=self.text_gold)
        
        self.entrada.configure(bg=self.bg_entry, fg=self.text_main, insertbackground=self.text_main)
        self.monitor_a.configure(bg=self.color_monitor, fg=self.text_monitor_a)
        self.monitor_b.configure(bg=self.color_monitor, fg=self.text_monitor_b)
        
        self.btn_tema.configure(bg=self.bg_btn_tema, fg=self.fg_btn_tema)
        
        for f in self.base_monitor_a_frames + self.base_monitor_b_frames:
            if f.winfo_class() == "Frame" and f.cget("width") in [24, 75]:
                f.configure(bg="#098698" if self.tema_actual == "oscuro" else "#505A63")
            else:
                f.configure(bg=self.bg_container)

        self.canvas_a.configure(bg=self.bg_container)
        self.canvas_b.configure(bg=self.bg_container)
        self.canvas_canal.configure(bg=self.bg_warm)
        
        self.color_flecha_base = "#098698" if self.tema_actual == "oscuro" else "#505A63"
        self.canvas_canal.itemconfig(self.flecha, fill=self.color_flecha_base)
        
        self.canvas_a.delete("all")
        self.canvas_b.delete("all")
        self.rects_a.clear()
        self.rects_b.clear()
        self._dibujar_nodos_estilizados()

    def _create_rounded_rect(self, canvas, x1, y1, x2, y2, r, **kwargs):
        points = [x1+r, y1, x1+r, y1, x2-r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y1+r, x2, y2-r, x2, y2-r, x2, y2, x2-r, y2, x2-r, y2, x1+r, y2, x1+r, y2, x1, y2, x1, y2-r, x1, y2-r, x1, y1+r, x1, y1+r, x1, y1]
        return canvas.create_polygon(points, **kwargs, smooth=True)

    def _dibujar_nodos_estilizados(self):
        outline_col = "#164046" if self.tema_actual == "oscuro" else "#3D444B"
        for i in range(7):
            capa = self.nombres_a[i]
            col = self.colores_capas[capa]
            x = 10 + (i * 68)
            r = self._create_rounded_rect(self.canvas_a, x, 20, x+58, 80, r=8, fill=col, outline=outline_col, width=2)
            
            # Legibilidad dinámica según el fondo de la capa
            txt_color = "#11161B" if capa in ["APL", "PRE", "SES"] else "#ffffff"
            self.canvas_a.create_text(x+29, 50, text=capa, font=("Arial", 10, "bold"), fill=txt_color)
            self.rects_a.append((r, col))
        
        for i in range(7):
            capa = self.nombres_b[i]
            col = self.colores_capas[capa]
            x = 10 + (i * 68)
            r = self._create_rounded_rect(self.canvas_b, x, 20, x+58, 80, r=8, fill=col, outline=outline_col, width=2)
            
            txt_color = "#11161B" if capa in ["APL", "PRE", "SES"] else "#ffffff"
            self.canvas_b.create_text(x+29, 50, text=capa, font=("Arial", 10, "bold"), fill=txt_color)
            self.rects_b.append((r, col))

    def crear_base_monitor(self, parent):
        color_pie = "#098698" if self.tema_actual == "oscuro" else "#505A63"
        base_frame = tk.Frame(parent, bg=parent.cget("bg"))
        base_frame.pack(pady=(0, 2))
        f1 = tk.Frame(base_frame, width=24, height=12, bg=color_pie)
        f1.pack()
        f2 = tk.Frame(base_frame, width=75, height=5, bg=color_pie)
        f2.pack()
        return [base_frame, f1, f2]

    def dibujar_canal_alternativo(self):
        line_col = "#098698" if self.tema_actual == "oscuro" else "#505A63"
        self.canvas_canal.create_line(15, 55, 205, 55, fill=line_col, width=3)
        self.canvas_canal.create_line(85, 40, 105, 70, fill="#098698", width=2)
        self.canvas_canal.create_line(105, 70, 125, 40, fill="#098698", width=2)

    def log_a(self, text):
        self.monitor_a.insert(tk.END, text + "\n")
        self.monitor_a.see(tk.END)
        self.root.update()

    def log_b(self, text):
        self.monitor_b.insert(tk.END, text + "\n")
        self.monitor_b.see(tk.END)
        self.root.update()

    def resetear(self):
        self.monitor_a.delete(1.0, tk.END)
        self.monitor_b.delete(1.0, tk.END)
        self.canvas_canal.itemconfig(self.flecha, fill=self.color_flecha_base)
        
        for item, color_orig in self.rects_a:
            self.canvas_a.itemconfig(item, fill=color_orig)
        for item, color_orig in self.rects_b:
            self.canvas_b.itemconfig(item, fill=color_orig)

    def transmitir(self):
        msg = self.entrada.get().strip()
        
        if not msg:
            messagebox.showwarning("Advertencia", "Debe escribir texto para enviar")
            return
            
        self.resetear()
        
        traza_emisor = [
            ("[L7:APL] Data", "Data packet: 1 [L7] 2"),
            ("[L6:PRE] Data ponsy", "Data packet: 2 [L6] 3"),
            ("[L5:SES] Data powis", "Data packet: 3 [L5] 6"),
            ("[L4:TRA] Transtración protatal", "Data packet: 4 [L4] 9"),
            ("[L3:RED] Comunicación contanta", "Data packet: 5 [L3] 4"),
            ("[L2:ENL] Decenzovistor\n[L2:RED] Comunicación ts el medio data", "Data packet: 6 [L2] 1"),
            ("[L1:FIS] Proceso estado:\n[L1:ENL] Receptor, el rsonal fisico", "Data packet: 7 [L1] 7")
        ]
        
        data_pdu = msg
        for i in range(7):
            item, color_orig = self.rects_a[i]
            self.canvas_a.itemconfig(item, fill=self.color_activo)
            
            wq = random.expovariate(3.5)
            lines = traza_emisor[i][0].split('\n')
            for line in lines:
                self.log_a(line)
                
            self.log_a(f" -> PDU: {data_pdu[:30]}... (Wq: {wq:.4f}s)")
            
            if i == 1:
                data_pdu = base64.b64encode(data_pdu.encode()).decode()
                self.log_a(" -> [PRE] Datos convertidos exitosamente a Base64.")
                
            time.sleep(0.3)
            self.log_a(f"      {traza_emisor[i][1]}")
            time.sleep(0.2)
            self.canvas_a.itemconfig(item, fill=color_orig)
        
        self.canvas_canal.itemconfig(self.flecha, fill="#098698")
        self.log_a("\n[MEDIO] Sincronizando trama de bits...")
        self.log_a(">>> [CANAL] Bits transmitidos íntegramente por el medio físico.")
        time.sleep(0.6)
        self.log_b(">>> [CANAL] Flujo de datos de entrada detectado en la interfaz.\n")
        
        traza_receptor = [
            ("[L1:FIS] Proceso estado:\n[L2:ENL] Receptor, el rsonal fisico", "Data packet: 1 [L1] 2"),
            ("[L2:ENL] Decenzovistor\n[L3:RED] Comunicación ts el medio data", "Data packet: 2 [L2] 5"),
            ("[L3:RED] Comunicacios contanta", "Data packet: 3 [L3] 4"),
            ("[L4:TRA] Transtración protatal", "Data packet: 4 [L4] 1"),
            ("[L5:SES] Data powis", "Data packet: 5 [L5] 8"),
            ("[L6:PRE] Data pooxy", "Data packet: 6 [L6] 3"),
            ("[L7:APL] Data", "Data packet: 7 [L7] 9")
        ]
        
        for i in range(7):
            item, color_orig = self.rects_b[i]
            self.canvas_b.itemconfig(item, fill=self.color_activo)
            
            lines = traza_receptor[i][0].split('\n')
            for line in lines:
                self.log_b(line)
                
            if i == 5:
                try:
                    data_pdu = base64.b64decode(data_pdu.encode()).decode()
                    self.log_b(" -> [PRE] Decodificación de presentación procesada con éxito.")
                except Exception:
                    pass
                    
            time.sleep(0.3)
            self.log_b(f"      {traza_receptor[i][1]}")
            time.sleep(0.2)
            self.canvas_b.itemconfig(item, fill=color_orig)
            
        self.log_b(f"\n{'-'*50}\n➔ [MENSAJE RECONSTRUIDO]: {data_pdu}\n{'-'*50}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorOSI_UNEMI_Final(root)
    root.mainloop()