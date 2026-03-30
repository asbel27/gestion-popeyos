"""
Interfaz gráfica para el sistema de control de Popeyos.
Proporciona una experiencia amigable e intuitiva para gestionar el inventario y ventas.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
from modelo import ControlPopeyos, Venta


class InterfazPopeyos:
    """Interfaz gráfica para el sistema de control de Popeyos."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Control de Popeyos")
        self.root.geometry("1080x970")  # Ventana más grande
        self.root.resizable(True, True)
        self.root.configure(bg="#f0f5f9")
        
        # Sistema de control
        self.sistema = ControlPopeyos()
        
        # Bandera para saber si el sistema está inicializado
        self.sistema_inicializado = False
        
        # Colores del tema - colores vivos para mejor visibilidad
        self.colores = {
            "primario": "#0066CC",      # Azul fuerte
            "secundario": "#9932CC",    # Púrpura
            "exito": "#00AA00",          # Verde fuerte
            "alerta": "#FF8800",         # Naranja
            "peligro": "#DD0000",        # Rojo fuerte
            "fondo": "#f0f5f9",
            "blanco": "#FFFFFF",
            "gris": "#666666",
            "texto": "#1E293B"
        }
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Construir interfaz
        self.construir_encabezado()
        self.construir_panel_configuracion()
        self.construir_panel_ventas()
        self.construir_panel_estadisticas()
        self.construir_panel_fuga()
        # Historial ahora se ve desde el botón "📋 HISTORIAL"
        self.construir_panel_acciones()
        
        # Intentar cargar datos guardados
        if self.sistema.cargar_estado():
            self.sistema_inicializado = True
            self.actualizar_interfaz()
            # Llenar los campos con los datos cargados
            self.entrada_cantidad.insert(0, str(self.sistema.cantidad_inicial))
            self.entrada_costo.insert(0, str(self.sistema.precio_costo))
            self.entrada_venta.insert(0, str(self.sistema.precio_venta))
            # Habilitar botón de vender
            self.boton_vender.configure(
                bg=self.colores["exito"],
                fg="white",
                state="normal"
            )
            self.boton_inicializar.configure(
                text="Sistema Configurado",
                bg=self.colores["exito"]
            )
            messagebox.showinfo("Bienvenido", "Datos cargados exitosamente!\nYa puedes comenzar a vender popeyos.")
        else:
            self.mostrar_estado_inicial()
    
    def configurar_estilo(self):
        """Configura los estilos de los widgets."""
        style = ttk.Style()
        style.theme_use("clam")
        
        # Estilo para botones principales
        style.configure("BotonPrincipal.TButton", 
                       font=("Arial", 12, "bold"),
                       padding=10,
                       background=self.colores["primario"])
        
        # Estilo para botones de acción
        style.configure("BotonAccion.TButton",
                       font=("Arial", 10),
                       padding=8)
        
        # Estilo para botones de éxito
        style.configure("BotonExito.TButton",
                       font=("Arial", 11, "bold"),
                       padding=10,
                       background=self.colores["exito"])
        
        # Estilo para botones de peligro
        style.configure("BotonPeligro.TButton",
                       font=("Arial", 10),
                       padding=8,
                       background=self.colores["peligro"])
    
    def crear_frame_con_estilo(self, parent, titulo, bg_color):
        """Crea un frame con título y bordes redondeados."""
        frame = tk.Frame(parent, bg=bg_color, relief="flat", bd=0)
        
        # Título del frame
        label_titulo = tk.Label(
            frame,
            text=titulo,
            font=("Arial", 14, "bold"),
            bg=bg_color,
            fg=self.colores["texto"]
        )
        label_titulo.pack(anchor="w", pady=(0, 10))
        
        return frame
    
    def construir_encabezado(self):
        """Construye el encabezado de la aplicación."""
        header_frame = tk.Frame(self.root, bg=self.colores["primario"], height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        # Logo/Título
        titulo = tk.Label(
            header_frame,
            text="SISTEMA DE CONTROL DE POPEYOS",
            font=("Arial", 22, "bold"),
            bg=self.colores["primario"],
            fg="white"
        )
        titulo.pack(pady=15)
        
        # Subtítulo
        subtitulo = tk.Label(
            header_frame,
            text="Gestiona tu inventario y ventas de manera sencilla",
            font=("Arial", 10),
            bg=self.colores["primario"],
            fg="white"
        )
        subtitulo.pack()
    
    def construir_panel_configuracion(self):
        """Construye el panel de configuración inicial."""
        config_frame = tk.Frame(self.root, bg=self.colores["blanco"], relief="solid", bd=1)
        config_frame.pack(fill="x", padx=20, pady=(20, 10))
        
        # Título
        tk.Label(
            config_frame,
            text="CONFIGURACION DEL INVENTARIO",
            font=("Arial", 14, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(anchor="w", padx=15, pady=(15, 5))
        
        # Campos de entrada - todo en una fila
        campos_frame = tk.Frame(config_frame, bg=self.colores["blanco"])
        campos_frame.pack(fill="x", padx=15, pady=10)
        
        # Cantidad inicial
        tk.Label(
            campos_frame,
            text="Cantidad de Popeyos:",
            font=("Arial", 11),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).grid(row=0, column=0, sticky="e", padx=(0, 5), pady=8)
        
        self.entrada_cantidad = tk.Entry(campos_frame, font=("Arial", 12), width=10)
        self.entrada_cantidad.grid(row=0, column=1, sticky="w", pady=8, padx=(0, 20))
        
        # Precio de costo
        tk.Label(
            campos_frame,
            text="Precio de Costo (Bs.):",
            font=("Arial", 11),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).grid(row=0, column=2, sticky="e", padx=(0, 5), pady=8)
        
        self.entrada_costo = tk.Entry(campos_frame, font=("Arial", 12), width=10)
        self.entrada_costo.grid(row=0, column=3, sticky="w", pady=8, padx=(0, 20))
        
        # Precio de venta
        tk.Label(
            campos_frame,
            text="Precio de Venta (Bs.):",
            font=("Arial", 11),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).grid(row=0, column=4, sticky="e", padx=(0, 5), pady=8)
        
        self.entrada_venta = tk.Entry(campos_frame, font=("Arial", 12), width=10)
        self.entrada_venta.grid(row=0, column=5, sticky="w", pady=8, padx=(0, 20))
        
        # Botón de inicializar - más ancho y visible
        self.boton_inicializar = tk.Button(
            campos_frame,
            text="GUARDAR Y COMENZAR",
            font=("Arial", 12, "bold"),
            bg=self.colores["exito"],
            fg="white",
            relief="raised",
            bd=4,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.inicializar_sistema
        )
        self.boton_inicializar.grid(row=0, column=6, sticky="ew", pady=8, padx=(0, 0))
        
        # Hacer que el botón ocupe todo el espacio disponible
        campos_frame.grid_columnconfigure(6, weight=1)
        
        # Instrucciones
        tk.Label(
            campos_frame,
            text="Ingresa los datos y haz clic en GUARDAR Y COMENZAR para comenzar a vender",
            font=("Arial", 9),
            bg=self.colores["blanco"],
            fg=self.colores["gris"]
        ).grid(row=1, column=0, columnspan=7, sticky="w", pady=(5, 10))
        
        # Frame para recomendación de IA
        ia_frame = tk.Frame(campos_frame, bg=self.colores["blanco"])
        ia_frame.grid(row=2, column=0, columnspan=7, sticky="ew", pady=(5, 10))
        
        # Botón de recomendación IA
        tk.Button(
            ia_frame,
            text="🤖 IA: Recomendar Precio de Venta",
            font=("Arial", 10, "bold"),
            bg="#6C5CE7",
            fg="white",
            relief="raised",
            bd=3,
            padx=15,
            pady=5,
            cursor="hand2",
            command=self.mostrar_recomendacion_ia
        ).pack(side="left", padx=(0, 10))
        
        # Label para mostrar recomendación
        self.label_recomendacion = tk.Label(
            ia_frame,
            text="Ingresa cantidad y precio de costo para ver recomendación",
            font=("Arial", 10),
            bg=self.colores["blanco"],
            fg=self.colores["gris"],
            anchor="w"
        )
        self.label_recomendacion.pack(side="left", fill="x", expand=True)
    
    def construir_panel_ventas(self):
        """Construye el panel de ventas."""
        ventas_frame = tk.Frame(self.root, bg=self.colores["blanco"], relief="solid", bd=1)
        ventas_frame.pack(fill="x", padx=20, pady=10)
        
        # Título con contador
        titulo_frame = tk.Frame(ventas_frame, bg=self.colores["blanco"], height=60)
        titulo_frame.pack(fill="x", padx=15, pady=(15, 5))
        titulo_frame.pack_propagate(False)  # Mantener altura fija
        
        tk.Label(
            titulo_frame,
            text="PANEL DE VENTAS",
            font=("Arial", 14, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(side="left")
        
        # Stock disponible grande con botones de ajuste
        stock_frame = tk.Frame(titulo_frame, bg=self.colores["blanco"])
        stock_frame.pack(side="right", padx=(10, 0))
        
        self.label_stock = tk.Label(
            stock_frame,
            text="Stock: -",
            font=("Arial", 16, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["gris"]
        )
        self.label_stock.pack(side="right")
        
        # Botón para quitar stock (-)
        self.boton_quitar_stock = tk.Button(
            stock_frame,
            text="-",
            font=("Arial", 16, "bold"),
            bg=self.colores["peligro"],
            fg=self.colores["blanco"],
            width=2,
            command=self.quitar_stock,
            relief="raised",
            cursor="hand2"
        )
        self.boton_quitar_stock.pack(side="right", padx=5)
        
        # Botón para agregar stock (+)
        self.boton_agregar_stock = tk.Button(
            stock_frame,
            text="+",
            font=("Arial", 16, "bold"),
            bg=self.colores["exito"],
            fg=self.colores["blanco"],
            width=2,
            command=self.agregar_stock,
            relief="raised",
            cursor="hand2"
        )
        self.boton_agregar_stock.pack(side="right", padx=5)
        
        # Botón para registrar popeyos que uno se come
        self.boton_consumo_propio = tk.Button(
            stock_frame,
            text="😊",
            font=("Arial", 14),
            bg=self.colores["alerta"],
            fg=self.colores["blanco"],
            width=2,
            command=self.consumo_propio,
            relief="raised",
            cursor="hand2"
        )
        self.boton_consumo_propio.pack(side="right", padx=(5, 10))
        
        # Etiqueta descriptiva
        tk.Label(
            stock_frame,
            text="Ajustar:",
            font=("Arial", 10),
            bg=self.colores["blanco"],
            fg=self.colores["gris"]
        ).pack(side="right", padx=(0, 10))
        
        # Panel de datos del inventario
        datos_frame = tk.Frame(ventas_frame, bg="#f8fafc", relief="solid", bd=1)
        datos_frame.pack(fill="x", padx=15, pady=(10, 10))
        
        # Título del panel de datos
        tk.Label(
            datos_frame,
            text="DATOS DEL INVENTARIO",
            font=("Arial", 11, "bold"),
            bg="#f8fafc",
            fg=self.colores["primario"]
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        # Grid de datos
        datos_grid = tk.Frame(datos_frame, bg="#f8fafc")
        datos_grid.pack(fill="x", padx=10, pady=(0, 10))
        
        # Columna 1: Cantidad inicial
        self.label_cantidad_inicial = tk.Label(
            datos_grid,
            text="Cantidad Inicial: -",
            font=("Arial", 10),
            bg="#f8fafc",
            fg=self.colores["texto"]
        )
        self.label_cantidad_inicial.grid(row=0, column=0, padx=15, pady=5)
        
        # Columna 2: Precio de costo
        self.label_precio_costo = tk.Label(
            datos_grid,
            text="Precio Costo: Bs. 0.00",
            font=("Arial", 10),
            bg="#f8fafc",
            fg=self.colores["texto"]
        )
        self.label_precio_costo.grid(row=0, column=1, padx=15, pady=5)
        
        # Columna 3: Precio de venta
        self.label_precio_venta_dato = tk.Label(
            datos_grid,
            text="Precio Venta: Bs. 0.00",
            font=("Arial", 10),
            bg="#f8fafc",
            fg=self.colores["texto"]
        )
        self.label_precio_venta_dato.grid(row=0, column=2, padx=15, pady=5)
        
        # Columna 4: Ganancia por unidad
        self.label_ganancia_unidad_dato = tk.Label(
            datos_grid,
            text="Ganancia/Unidad: Bs. 0.00",
            font=("Arial", 10),
            bg="#f8fafc",
            fg=self.colores["exito"]
        )
        self.label_ganancia_unidad_dato.grid(row=0, column=3, padx=15, pady=5)
        
        # Botones de venta
        botones_frame = tk.Frame(ventas_frame, bg=self.colores["blanco"])
        botones_frame.pack(fill="x", padx=15, pady=(10, 15))
        
        # Botón vender con ventana emergente - color muy visible
        self.boton_vender = tk.Button(
            botones_frame,
            text="VENDER POPEYO",
            font=("Arial", 14, "bold"),
            bg="#FF6600",  # Naranja brillante
            fg="white",
            relief="raised",
            bd=4,
            padx=40,
            pady=12,
            cursor="hand2",
            state="disabled",
            command=self.abrir_ventana_vender
        )
        self.boton_vender.pack(side="left", padx=(0, 10))
        
        # Botón resetear todo (al lado del botón vender)
        tk.Button(
            botones_frame,
            text="RESETEAR TODO",
            font=("Arial", 14, "bold"),
            bg="#FF6600",
            fg="white",
            relief="raised",
            bd=4,
            padx=40,
            pady=12,
            cursor="hand2",
            command=self.resetear_inventario
        ).pack(side="left", padx=(0, 10))
        
        # Botón fiados
        self.boton_fiados = tk.Button(
            botones_frame,
            text="FIADOS",
            font=("Arial", 14, "bold"),
            bg="#9C27B0",  # Púrpura
            fg="white",
            relief="raised",
            bd=4,
            padx=40,
            pady=12,
            cursor="hand2",
            command=self.abrir_ventana_fiados
        )
        self.boton_fiados.pack(side="left", padx=(0, 10))
        
        # Botón historial de ventas
        self.boton_historial = tk.Button(
            botones_frame,
            text="📋 HISTORIAL",
            font=("Arial", 14, "bold"),
            bg="#2196F3",  # Azul
            fg="white",
            relief="raised",
            bd=4,
            padx=40,
            pady=12,
            cursor="hand2",
            command=self.abrir_ventana_historial
        )
        self.boton_historial.pack(side="left", padx=(0, 10))
        
        # Precio actual
        self.label_precio = tk.Label(
            botones_frame,
            text="Precio: Bs. 0.00",
            font=("Arial", 10),
            bg=self.colores["blanco"],
            fg=self.colores["gris"]
        )
        self.label_precio.pack(side="left", padx=20)
    
    def construir_panel_estadisticas(self):
        """Construye el panel de estadísticas."""
        stats_frame = tk.Frame(self.root, bg=self.colores["blanco"], relief="solid", bd=1)
        stats_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(
            stats_frame,
            text="ESTADISTICAS EN TIEMPO REAL",
            font=("Arial", 14, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(anchor="w", padx=15, pady=(15, 10))
        
        # Grid de estadísticas
        stats_grid = tk.Frame(stats_frame, bg=self.colores["blanco"])
        stats_grid.pack(fill="x", padx=15, pady=(0, 15))
        
        # Columna 1
        self.label_vendidos = self.crear_stat_card(stats_grid, "Vendidos", "0", 0, 0, self.colores["primario"])
        self.label_ganancia_unidad = self.crear_stat_card(stats_grid, "Ganancia/Unidad", "Bs. 0.00", 0, 1, self.colores["exito"])
        
        # Columna 2
        self.label_total_ventas = self.crear_stat_card(stats_grid, "Total Ventas", "Bs. 0.00", 0, 2, self.colores["secundario"])
        self.label_ganancia_total = self.crear_stat_card(stats_grid, "Ganancia Total", "Bs. 0.00", 0, 3, self.colores["exito"])
        
        # Columna 3
        self.label_invertido = self.crear_stat_card(stats_grid, "Total Invertido", "Bs. 0.00", 0, 4, self.colores["gris"])
        self.label_ganancia_esperada = self.crear_stat_card(stats_grid, "Ganancia Esperada", "Bs. 0.00", 0, 5, self.colores["alerta"])
        
        # Columna 4 - Fiados
        self.label_fiados_total = self.crear_stat_card(stats_grid, "Deben (Bs)", "Bs. 0.00", 0, 6, "#9C27B0")
        self.label_fiados_cantidad = self.crear_stat_card(stats_grid, "Fiados (uds)", "0", 0, 7, "#9C27B0")
        
        # Columna 5 - Consumo propio
        self.label_consumo_propio = self.crear_stat_card(stats_grid, "Consumo Propio", "0", 0, 8, self.colores["alerta"])
    
    def crear_stat_card(self, parent, titulo, valor, row, col, color):
        """Crea una tarjeta de estadística."""
        card = tk.Frame(parent, bg="#f8fafc", relief="solid", bd=1)
        card.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
        
        tk.Label(
            card,
            text=titulo,
            font=("Arial", 9),
            bg="#f8fafc",
            fg=color
        ).pack(pady=(8, 2))
        
        label = tk.Label(
            card,
            text=valor,
            font=("Arial", 14, "bold"),
            bg="#f8fafc",
            fg=self.colores["texto"]
        )
        label.pack(pady=(0, 8))
        
        return label
    
    def construir_panel_fuga(self):
        """Construye el panel de alerta de fuga."""
        self.frame_fuga = tk.Frame(self.root, bg=self.colores["exito"], relief="flat", bd=0)
        self.frame_fuga.pack(fill="x", padx=20, pady=10)
        
        self.label_fuga = tk.Label(
            self.frame_fuga,
            text="Inventario Sin Fugas",
            font=("Arial", 12, "bold"),
            bg=self.colores["exito"],
            fg="white"
        )
        self.label_fuga.pack(pady=10)
    
    def construir_panel_acciones(self):
        """Construye el panel de acciones (guardar, cargar, reiniciar)."""
        acciones_frame = tk.Frame(self.root, bg=self.colores["blanco"], relief="solid", bd=1)
        acciones_frame.pack(fill="x", padx=20, pady=(10, 20))
        
        tk.Label(
            acciones_frame,
            text="ACCIONES",
            font=("Arial", 12, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(anchor="w", padx=15, pady=(10, 5))
        
        botones_accion = tk.Frame(acciones_frame, bg=self.colores["blanco"])
        botones_accion.pack(fill="x", padx=15, pady=(0, 15))
        
        # Botón guardar
        tk.Button(
            botones_accion,
            text="GUARDAR DATOS",
            font=("Arial", 10, "bold"),
            bg=self.colores["primario"],
            fg="white",
            relief="raised",
            bd=3,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.guardar_datos
        ).pack(side="left", padx=(0, 10))
        
        # Botón generar reporte
        tk.Button(
            botones_accion,
            text="GENERAR REPORTE",
            font=("Arial", 10, "bold"),
            bg=self.colores["secundario"],
            fg="white",
            relief="raised",
            bd=3,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.generar_reporte
        ).pack(side="left", padx=(0, 10))
        
        # Botón reiniciar
        tk.Button(
            botones_accion,
            text="REINICIAR SISTEMA",
            font=("Arial", 10, "bold"),
            bg=self.colores["peligro"],
            fg="white",
            relief="raised",
            bd=3,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.reiniciar_sistema
        ).pack(side="left", padx=(0, 10))
        
        # Estado de validación
        self.label_validacion = tk.Label(
            acciones_frame,
            text="Estado de Ganancias: Sin ventas registradas",
            font=("Arial", 10),
            bg=self.colores["blanco"],
            fg=self.colores["gris"]
        )
        self.label_validacion.pack(anchor="w", padx=15, pady=(0, 10))
    
    def mostrar_recomendacion_ia(self):
        """Muestra la recomendación de precio de venta basada en IA."""
        try:
            cantidad = int(self.entrada_cantidad.get())
            costo = float(self.entrada_costo.get())
            
            if cantidad <= 0 or costo <= 0:
                self.label_recomendacion.configure(
                    text="⚠️ Ingresa valores válidos (mayor a 0) para obtener recomendación",
                    fg=self.colores["alerta"]
                )
                return
            
            # Obtener el precio de venta actual si existe (para comparación)
            precio_venta_actual = 0
            try:
                precio_venta_actual = float(self.entrada_venta.get()) if self.entrada_venta.get() else 0
            except ValueError:
                precio_venta_actual = 0
            
            # Obtener recomendación del modelo (pasando el precio actual para comparar)
            recomendacion = self.sistema.recomendar_precio_venta(cantidad, costo, precio_venta_actual)
            
            # Mostrar resultado
            if recomendacion["precio_recomendado"] > 0:
                # Construir mensaje detallado
                opciones_texto = ""
                if recomendacion.get("opciones_precios"):
                    opciones_texto = "\n📋 Opciones de precios:\n"
                    for opcion in recomendacion["opciones_precios"][:6]:  # Mostrar máximo 6 opciones
                        opciones_texto += (
                            f"  • Bs. {opcion['precio']:.0f} → Ganancia total: Bs. {opcion['ganancia_total']:.0f} "
                            f"({opcion['margen']:.0f}%)\n"
                        )
                
                # Mensaje base
                mensaje_detallado = (
                    f"📊 Análisis:\n"
                    f"• Costo total: Bs. {costo:.2f}\n"
                    f"• Cantidad: {cantidad} popeyos\n"
                    f"• Costo por unidad: Bs. {recomendacion['costo_por_unidad']:.2f}\n\n"
                    f"💰 Recomendación:\n"
                    f"Precio sugerido: Bs. {recomendacion['precio_recomendado']:.0f} por popeye\n"
                    f"Ganancia por unidad: Bs. {recomendacion['ganancia_por_unidad']:.2f}\n"
                    f"Margen: {recomendacion['margen_porcentaje']:.0f}%\n"
                    f"Ganancia total (si vendes todo): Bs. {recomendacion['ganancia_total_estimada']:.2f}\n"
                )
                
                # Agregar comparación si existe
                if recomendacion.get("comparacion"):
                    comparacion = recomendacion["comparacion"]
                    mensaje_detallado += (
                        f"\n{comparacion['mensaje_comparacion']}\n"
                    )
                
                mensaje_detallado += f"{opciones_texto}\n¿Deseas aplicar este precio?"
                
                # Mostrar en label principal con más contexto
                if recomendacion.get("comparacion"):
                    texto = (
                        f"💡 Precio sugerido: Bs. {recomendacion['precio_recomendado']:.0f} | "
                        f"Ganancia total: Bs. {recomendacion['ganancia_total_estimada']:.0f} | "
                        f"{'↑+' if recomendacion['comparacion']['diferencia_ganancia'] >= 0 else '↓'}{abs(recomendacion['comparacion']['diferencia_ganancia']):.0f} vs anterior"
                    )
                else:
                    texto = (
                        f"💡 Precio sugerido: Bs. {recomendacion['precio_recomendado']:.0f} por unidad | "
                        f"Ganancia: Bs. {recomendacion['ganancia_por_unidad']:.0f}/unidad | "
                        f"Margen: {recomendacion['margen_porcentaje']:.0f}%"
                    )
                self.label_recomendacion.configure(text=texto, fg=self.colores["exito"])
                
                aplicar = messagebox.askyesno("🤖 Recomendación IA", mensaje_detallado)
                if aplicar:
                    self.entrada_venta.delete(0, tk.END)
                    self.entrada_venta.insert(0, str(int(recomendacion["precio_recomendado"])))
            else:
                self.label_recomendacion.configure(
                    text=recomendacion["mensaje"],
                    fg=self.colores["alerta"]
                )
        except ValueError:
            self.label_recomendacion.configure(
                text="⚠️ Ingresa valores numéricos válidos",
                fg=self.colores["alerta"]
            )
    
    def inicializar_sistema(self):
        """Inicializa el sistema con los valores ingresados y guarda automáticamente."""
        try:
            cantidad = int(self.entrada_cantidad.get())
            costo = float(self.entrada_costo.get())
            venta = float(self.entrada_venta.get())
            
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                return
            if costo < 0 or venta < 0:
                messagebox.showerror("Error", "Los precios no pueden ser negativos")
                return
            if venta <= costo:
                messagebox.showwarning("Advertencia", "El precio de venta debe ser mayor al costo para obtener ganancias")
            
            # Inicializar el sistema
            self.sistema.inicializar(cantidad, costo, venta)
            self.sistema_inicializado = True
            
            # Guardar automáticamente
            self.sistema.guardar_estado()
            
            # Actualizar interfaz
            self.actualizar_interfaz()
            
            # Habilitar botón de vender con color visible
            self.boton_vender.configure(
                bg="#FF6600",
                fg="white",
                state="normal"
            )
            self.boton_inicializar.configure(
                text="Sistema Configurado",
                bg=self.colores["exito"]
            )
            
            messagebox.showinfo("Exito", f"Sistema listo con {cantidad} popeyos!\n\nPrecio de costo: Bs. {costo:.2f}\nPrecio de venta: Bs. {venta:.2f}\nGanancia por unidad: Bs. {venta - costo:.2f}\n\nYa puedes comenzar a vender!")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingresa valores numericos validos")
    
    def abrir_ventana_vender(self):
        """Abre una ventana para vender popeyos."""
        if not self.sistema_inicializado:
            messagebox.showwarning("Advertencia", "Primero debes configurar el sistema en el panel superior")
            return
        
        if self.sistema.cantidad_actual <= 0:
            messagebox.showerror("Sin Stock", "No hay popeyos disponibles!\n\nDebes reiniciar el sistema para agregar mas popeyos.")
            return
        
        # Crear ventana emergente
        ventana_venta = tk.Toplevel(self.root)
        ventana_venta.title("Vender Popeyos")
        ventana_venta.geometry("500x550")
        ventana_venta.resizable(False, False)
        ventana_venta.configure(bg=self.colores["blanco"])
        ventana_venta.transient(self.root)
        ventana_venta.grab_set()
        
        # Centrar ventana
        ventana_venta.update_idletasks()
        x = (ventana_venta.winfo_screenwidth() // 2) - (500 // 2)
        y = (ventana_venta.winfo_screenheight() // 2) - (550 // 2)
        ventana_venta.geometry(f"500x550+{x}+{y}")
        
        # Título
        tk.Label(
            ventana_venta,
            text="VENTA DE POPEYOS",
            font=("Arial", 20, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["primario"]
        ).pack(pady=15)
        
        # Stock disponible
        tk.Label(
            ventana_venta,
            text=f"Stock disponible: {self.sistema.cantidad_actual} popeyos",
            font=("Arial", 14, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["exito"]
        ).pack(pady=10)
        
        # Precio por unidad (costo_por_unidad = precio_costo / cantidad_inicial)
        costo_por_unidad = self.sistema.precio_costo / self.sistema.cantidad_inicial if self.sistema.cantidad_inicial > 0 else 0
        ganancia_unidad = self.sistema.precio_venta - costo_por_unidad
        tk.Label(
            ventana_venta,
            text=f"Precio de venta: Bs. {self.sistema.precio_venta:.2f} | Ganancia: Bs. {ganancia_unidad:.2f}",
            font=("Arial", 12),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(pady=5)
        
        # Campo para cantidad
        tk.Label(
            ventana_venta,
            text="Cuantos popeyos deseas vender?",
            font=("Arial", 13, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(pady=15)
        
        entrada_cantidad = tk.Entry(
            ventana_venta,
            font=("Arial", 18),
            justify="center",
            width=10
        )
        entrada_cantidad.pack(pady=10)
        entrada_cantidad.focus()
        
        # Preview de la venta
        preview_frame = tk.Frame(ventana_venta, bg="#f8fafc", relief="solid", bd=1)
        preview_frame.pack(fill="x", padx=30, pady=10)
        
        tk.Label(
            preview_frame,
            text="Preview de Venta:",
            font=("Arial", 12, "bold"),
            bg="#f8fafc",
            fg=self.colores["primario"]
        ).pack(pady=(5, 0))
        
        label_preview = tk.Label(
            preview_frame,
            text="Ingresa la cantidad para ver el preview",
            font=("Arial", 12),
            bg="#f8fafc",
            fg=self.colores["gris"]
        )
        label_preview.pack(pady=8)
        
        def actualizar_preview(event=None):
            """Actualiza el preview de la venta."""
            try:
                cantidad_vender = int(entrada_cantidad.get())
                if cantidad_vender <= 0:
                    label_preview.configure(text="La cantidad debe ser mayor a 0", fg=self.colores["peligro"])
                    return
                if cantidad_vender > self.sistema.cantidad_actual:
                    label_preview.configure(
                        text=f"Stock insuficiente! Solo hay {self.sistema.cantidad_actual}",
                        fg=self.colores["alerta"]
                    )
                    return
                
                venta_total = cantidad_vender * self.sistema.precio_venta
                ganancia_total = venta_total - self.sistema.precio_costo
                
                label_preview.configure(
                    text=f"Total venta: Bs. {venta_total:.2f} | Ganancia: Bs. {ganancia_total:.2f}",
                    fg=self.colores["exito"]
                )
            except ValueError:
                label_preview.configure(text="Ingresa un numero valido", fg=self.colores["gris"])
        
        entrada_cantidad.bind("<KeyRelease>", actualizar_preview)
        
        # Función para procesar la venta
        def procesar_venta():
            try:
                cantidad_vender = int(entrada_cantidad.get())
                
                if cantidad_vender <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                    return
                
                if cantidad_vender > self.sistema.cantidad_actual:
                    messagebox.showerror("Stock Insuficiente", 
                        f"Solo hay {self.sistema.cantidad_actual} popeyos disponibles")
                    return
                
                # Calcular totales (fórmula: Ganancia = (Cantidad × Precio) - Costo Total)
                venta_total = cantidad_vender * self.sistema.precio_venta
                ganancia_total = venta_total - self.sistema.precio_costo
                
                # Realizar las ventas
                for _ in range(cantidad_vender):
                    self.sistema.vender_popeyo()
                
                # Guardar automáticamente después de cada venta
                self.sistema.guardar_estado()
                
                # Actualizar interfaz
                self.actualizar_interfaz()
                
                # Feedback visual en el botón
                self.boton_vender.configure(bg=self.colores["exito"])
                self.root.after(200, lambda: self.boton_vender.configure(bg="#FF6600"))
                
                # Verificar si hay alerta de ganancias
                estado_ganancias = self.sistema.estado_ganancias
                mensaje_alerta = ""
                if "EXCESO" in estado_ganancias or "DEFICIT" in estado_ganancias:
                    mensaje_alerta = f"\n\nALERTA DE GANANCIAS!\n{estado_ganancias}"
                
                # Verificar si se acabó el stock
                stock_msg = ""
                if self.sistema.cantidad_actual == 0:
                    stock_msg = "\n\nATENCION! Te quedaste sin stock.\nDebes reiniciar el sistema para agregar mas popeyos."
                    self.boton_vender.configure(
                        bg=self.colores["gris"],
                        state="disabled"
                    )
                
                # Cerrar ventana
                ventana_venta.destroy()
                
                # Mostrar resumen de la venta
                messagebox.showinfo(
                    "Venta Realizada!",
                    f"Se vendieron {cantidad_vender} popeyos\n\n"
                    f"Total venta: Bs. {venta_total:.2f}\n"
                    f"Costo total: Bs. {costo_total:.2f}\n"
                    f"Ganancia: Bs. {ganancia_total:.2f}\n\n"
                    f"Stock restante: {self.sistema.cantidad_actual} popeyos"
                    f"{mensaje_alerta}"
                    f"{stock_msg}"
                )
                
            except ValueError:
                messagebox.showerror("Error", "Por favor ingresa un numero valido")
        
        # Botones
        botones_frame = tk.Frame(ventana_venta, bg=self.colores["blanco"])
        botones_frame.pack(pady=20)
        
        tk.Button(
            botones_frame,
            text="ACEPTAR VENTA",
            font=("Arial", 13, "bold"),
            bg=self.colores["exito"],
            fg="white",
            relief="raised",
            bd=4,
            padx=25,
            pady=10,
            cursor="hand2",
            command=procesar_venta
        ).pack(side="left", padx=10)
        
        tk.Button(
            botones_frame,
            text="CANCELAR",
            font=("Arial", 13),
            bg=self.colores["gris"],
            fg="white",
            relief="raised",
            bd=4,
            padx=25,
            pady=10,
            cursor="hand2",
            command=ventana_venta.destroy
        ).pack(side="left", padx=10)
        
        # Bind Enter key
        entrada_cantidad.bind("<Return>", lambda e: procesar_venta())
    
    def _ventana_agregar_mas_fiado(self, ventana_principal, lista_fiados, fiados_actuales):
        """Abre ventana para añadir más popeyos a un fiado existente."""
        # Crear ventana
        ventana_agregar = tk.Toplevel(self.root)
        ventana_agregar.title("Añadir más popeyos fiados")
        ventana_agregar.geometry("500x450")
        ventana_agregar.configure(bg=self.colores["blanco"])
        ventana_agregar.transient(self.root)
        ventana_agregar.grab_set()
        
        # Título
        tk.Label(
            ventana_agregar,
            text="➕ AÑADIR MÁS POPEYOS FIADOS",
            font=("Arial", 16, "bold"),
            bg=self.colores["blanco"],
            fg="#FF9800"
        ).pack(pady=15)
        
        tk.Label(
            ventana_agregar,
            text="Selecciona la persona y la cantidad adicional:",
            font=("Arial", 11),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(pady=5)
        
        # Frame para seleccionar persona
        frame_persona = tk.LabelFrame(
            ventana_agregar,
            text="Seleccionar Persona",
            font=("Arial", 11, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"],
            padx=10,
            pady=10
        )
        frame_persona.pack(fill="x", padx=20, pady=10)
        
        scrollbar_personas = tk.Scrollbar(frame_persona)
        scrollbar_personas.pack(side="right", fill="y")
        
        lista_personas = tk.Listbox(
            frame_persona,
            font=("Arial", 11),
            height=6,
            yscrollcommand=scrollbar_personas.set,
            selectmode="single"
        )
        lista_personas.pack(side="left", fill="both", expand=True)
        scrollbar_personas.config(command=lista_personas.yview)
        
        # Llenar lista con fiados pendientes
        self.sistema.cargar_estado()  # Recargar datos
        fiados_refresh = self.sistema.fiados_pendientes
        for fiado in fiados_refresh:
            lista_personas.insert(tk.END, f"#{fiado.id} | {fiado.nombre} | Debe: {fiado.cantidad} popeyos | Bs. {fiado.total:.2f}")
        
        # Campo para cantidad adicional
        frame_cantidad = tk.Frame(ventana_agregar, bg=self.colores["blanco"])
        frame_cantidad.pack(pady=10)
        
        tk.Label(
            frame_cantidad,
            text="Cantidad adicional de popeyos:",
            font=("Arial", 11),
            bg=self.colores["blanco"]
        ).pack(side="left", padx=5)
        
        entrada_cantidad_adicional = tk.Entry(frame_cantidad, font=("Arial", 11), width=10)
        entrada_cantidad_adicional.pack(side="left", padx=5)
        
        def añadir_mas():
            seleccion = lista_personas.curselection()
            if not seleccion:
                messagebox.showwarning("Advertencia", "Selecciona una persona de la lista")
                return
            
            try:
                cantidad_adicional = int(entrada_cantidad_adicional.get())
            except ValueError:
                messagebox.showerror("Error", "Ingresa una cantidad válida")
                return
            
            if cantidad_adicional <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                return
            
            if cantidad_adicional > self.sistema.cantidad_actual:
                messagebox.showerror("Error", f"No hay suficiente stock. Solo hay {self.sistema.cantidad_actual} popeyos.")
                return
            
            texto = lista_personas.get(seleccion[0])
            id_fiado = int(texto.split("|")[0].replace("#", "").strip())
            
            fiado = self.sistema.agregar_mas_a_fiado(id_fiado, cantidad_adicional)
            if fiado:
                self.sistema.guardar_estado()
                self.actualizar_interfaz()
                messagebox.showinfo("Éxito", f"Se añadieron {cantidad_adicional} popeyos a {fiado.nombre}\nTotal ahora: {fiado.cantidad} popeyos | Bs. {fiado.total:.2f}")
                ventana_agregar.destroy()
                ventana_principal.deiconify()
                # Actualizar la lista principal
                lista_fiados.delete(0, tk.END)
                for f in self.sistema.fiados_pendientes:
                    lista_fiados.insert(tk.END, f"#{f.id} | {f.nombre} | {f.cantidad} popeyos | Bs. {f.total:.2f} | {f.fecha[:10]}")
            else:
                messagebox.showerror("Error", "No se pudo añadir más popeyos")
        
        # Botones
        frame_botones = tk.Frame(ventana_agregar, bg=self.colores["blanco"])
        frame_botones.pack(pady=15)
        
        tk.Button(
            frame_botones,
            text="AÑADIR",
            font=("Arial", 12, "bold"),
            bg="#FF9800",
            fg="white",
            relief="raised",
            bd=3,
            padx=20,
            pady=8,
            cursor="hand2",
            command=añadir_mas
        ).pack(side="left", padx=10)
        
        tk.Button(
            frame_botones,
            text="CANCELAR",
            font=("Arial", 11),
            bg=self.colores["gris"],
            fg="white",
            relief="raised",
            bd=3,
            padx=20,
            pady=8,
            cursor="hand2",
            command=lambda: [ventana_agregar.destroy(), ventana_principal.deiconify()]
        ).pack(side="left", padx=10)
    
    def abrir_ventana_historial(self):
        """Abre una ventana para ver el historial completo de ventas."""
        if not self.sistema_inicializado:
            messagebox.showwarning("Advertencia", "Primero debes configurar el sistema.")
            return
        
        # Crear ventana
        ventana_historial = tk.Toplevel(self.root)
        ventana_historial.title("Historial de Ventas")
        ventana_historial.geometry("800x600")
        ventana_historial.configure(bg=self.colores["blanco"])
        ventana_historial.transient(self.root)
        ventana_historial.grab_set()
        
        # Título
        tk.Label(
            ventana_historial,
            text="📋 HISTORIAL DE VENTAS",
            font=("Arial", 18, "bold"),
            bg=self.colores["blanco"],
            fg="#2196F3"
        ).pack(pady=15)
        
        # Resumen
        frame_resumen = tk.Frame(ventana_historial, bg="#e3f2fd", relief="solid", bd=2)
        frame_resumen.pack(fill="x", padx=20, pady=(0, 15))
        
        resumen_texto = f"Total de ventas: {len(self.sistema.historial)} | Ganancia total: Bs. {sum(v.ganancia for v in self.sistema.historial):.2f}"
        tk.Label(
            frame_resumen,
            text=resumen_texto,
            font=("Arial", 12, "bold"),
            bg="#e3f2fd",
            fg="#2196F3"
        ).pack(pady=10)
        
        # Tabs para separar ventas normales y fiados pagados
        notebook = tk.ttk.Notebook(ventana_historial)
        notebook.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        # Tab 1: Ventas normales
        tab_ventas = tk.Frame(notebook, bg=self.colores["blanco"])
        notebook.add(tab_ventas, text="Ventas Normales")
        
        # Tab 2: Fiados Pagados
        tab_fiados = tk.Frame(notebook, bg=self.colores["blanco"])
        notebook.add(tab_fiados, text="Fiados Pagados")
        
        # ============== TAB VENTAS NORMALES ==============
        frame_lista_ventas = tk.Frame(tab_ventas, bg=self.colores["blanco"])
        frame_lista_ventas.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Headers
        header_frame = tk.Frame(frame_lista_ventas, bg="#f5f5f5")
        header_frame.pack(fill="x")
        
        tk.Label(header_frame, text="#", font=("Arial", 10, "bold"), bg="#f5f5f5", width=5).pack(side="left", padx=5)
        tk.Label(header_frame, text="Fecha", font=("Arial", 10, "bold"), bg="#f5f5f5", width=20).pack(side="left", padx=5)
        tk.Label(header_frame, text="Precio Venta", font=("Arial", 10, "bold"), bg="#f5f5f5", width=15).pack(side="left", padx=5)
        tk.Label(header_frame, text="Ganancia", font=("Arial", 10, "bold"), bg="#f5f5f5", width=15).pack(side="left", padx=5)
        
        # Scrollbar
        scrollbar_ventas = tk.Scrollbar(frame_lista_ventas)
        scrollbar_ventas.pack(side="right", fill="y")
        
        canvas_ventas = tk.Canvas(frame_lista_ventas, yscrollcommand=scrollbar_ventas.set, bg=self.colores["blanco"])
        canvas_ventas.pack(side="left", fill="both", expand=True)
        scrollbar_ventas.config(command=canvas_ventas.yview)
        
        # Frame interno para las ventas
        frame_items_ventas = tk.Frame(canvas_ventas, bg=self.colores["blanco"])
        canvas_ventas.create_window((0, 0), window=frame_items_ventas, anchor="nw")
        
        # Agregar ventas normales (las que no son de fiados)
        for venta in self.sistema.historial:
            item_frame = tk.Frame(frame_items_ventas, bg=self.colores["blanco"], relief="solid", bd=1)
            item_frame.pack(fill="x", pady=2)
            
            tk.Label(item_frame, text=f"#{venta.id}", font=("Arial", 9), bg=self.colores["blanco"], width=5).pack(side="left", padx=5)
            tk.Label(item_frame, text=venta.fecha[:19], font=("Arial", 9), bg=self.colores["blanco"], width=20).pack(side="left", padx=5)
            tk.Label(item_frame, text=f"Bs. {venta.precio_venta:.2f}", font=("Arial", 9), bg=self.colores["blanco"], width=15).pack(side="left", padx=5)
            color_ganancia = self.colores["exito"] if venta.ganancia >= 0 else self.colores["peligro"]
            tk.Label(item_frame, text=f"Bs. {venta.ganancia:.2f}", font=("Arial", 9, "bold"), bg=self.colores["blanco"], fg=color_ganancia, width=15).pack(side="left", padx=5)
        
        # ============== TAB FIADOS PAGADOS ==============
        frame_lista_fiados = tk.Frame(tab_fiados, bg=self.colores["blanco"])
        frame_lista_fiados.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Headers
        header_frame_f = tk.Frame(frame_lista_fiados, bg="#f5f5f5")
        header_frame_f.pack(fill="x")
        
        tk.Label(header_frame_f, text="#", font=("Arial", 10, "bold"), bg="#f5f5f5", width=5).pack(side="left", padx=5)
        tk.Label(header_frame_f, text="Fecha", font=("Arial", 10, "bold"), bg="#f5f5f5", width=20).pack(side="left", padx=5)
        tk.Label(header_frame_f, text="Total Pagado", font=("Arial", 10, "bold"), bg="#f5f5f5", width=15).pack(side="left", padx=5)
        tk.Label(header_frame_f, text="Ganancia", font=("Arial", 10, "bold"), bg="#f5f5f5", width=15).pack(side="left", padx=5)
        
        # Scrollbar
        scrollbar_fiados = tk.Scrollbar(frame_lista_fiados)
        scrollbar_fiados.pack(side="right", fill="y")
        
        canvas_fiados = tk.Canvas(frame_lista_fiados, yscrollcommand=scrollbar_fiados.set, bg=self.colores["blanco"])
        canvas_fiados.pack(side="left", fill="both", expand=True)
        scrollbar_fiados.config(command=canvas_fiados.yview)
        
        # Frame interno para los fiados
        frame_items_fiados = tk.Frame(canvas_fiados, bg=self.colores["blanco"])
        canvas_fiados.create_window((0, 0), window=frame_items_fiados, anchor="nw")
        
        # Agregar fiados pagados (identificados por tener fecha de pago diferente)
        fiados_pagados = [f for f in self.sistema.fiados if f.pagado]
        for fiado in fiados_pagados:
            item_frame = tk.Frame(frame_items_fiados, bg=self.colores["blanco"], relief="solid", bd=1)
            item_frame.pack(fill="x", pady=2)
            
            tk.Label(item_frame, text=f"#{fiado.id}", font=("Arial", 9), bg=self.colores["blanco"], width=5).pack(side="left", padx=5)
            tk.Label(item_frame, text=fiado.fecha[:19], font=("Arial", 9), bg=self.colores["blanco"], width=20).pack(side="left", padx=5)
            tk.Label(item_frame, text=f"Bs. {fiado.total:.2f}", font=("Arial", 9), bg=self.colores["blanco"], width=15).pack(side="left", padx=5)
            costo_fiado = fiado.cantidad * (self.sistema.precio_costo / self.sistema.cantidad_inicial if self.sistema.cantidad_inicial > 0 else 0)
            ganancia_fiado = fiado.total - costo_fiado
            color_ganancia = self.colores["exito"] if ganancia_fiado >= 0 else self.colores["peligro"]
            tk.Label(item_frame, text=f"Bs. {ganancia_fiado:.2f}", font=("Arial", 9, "bold"), bg=self.colores["blanco"], fg=color_ganancia, width=15).pack(side="left", padx=5)
        
        # Actualizar scroll region
        frame_items_ventas.update_idletasks()
        canvas_ventas.configure(scrollregion=canvas_ventas.bbox("all"))
        frame_items_fiados.update_idletasks()
        canvas_fiados.configure(scrollregion=canvas_fiados.bbox("all"))
        
        # Botón cerrar
        tk.Button(
            ventana_historial,
            text="CERRAR",
            font=("Arial", 12),
            bg=self.colores["gris"],
            fg="white",
            relief="raised",
            bd=3,
            padx=25,
            pady=10,
            cursor="hand2",
            command=ventana_historial.destroy
        ).pack(pady=15)
    
    def abrir_ventana_fiados(self):
        """Abre una ventana para manejar fiados."""
        if not self.sistema_inicializado:
            messagebox.showwarning("Advertencia", "Primero debes configurar el sistema.")
            return
        
        # Crear ventana
        ventana_fiados = tk.Toplevel(self.root)
        ventana_fiados.title("FIADOS - Quién debe")
        ventana_fiados.geometry("700x650")
        ventana_fiados.configure(bg=self.colores["blanco"])
        ventana_fiados.transient(self.root)
        ventana_fiados.grab_set()
        
        # Título
        tk.Label(
            ventana_fiados,
            text="💰 GESTIÓN DE FIADOS",
            font=("Arial", 18, "bold"),
            bg=self.colores["blanco"],
            fg="#9C27B0"
        ).pack(pady=15)
        
        # Resumen de fiados pendientes
        frame_resumen = tk.Frame(ventana_fiados, bg="#f3e5f5", relief="solid", bd=2)
        frame_resumen.pack(fill="x", padx=20, pady=(0, 15))
        
        resumen_texto = f"Total pendiente: Bs. {self.sistema.total_fiados_pendientes:.2f} | Popeyos fiados: {self.sistema.cantidad_fiados_pendientes}"
        tk.Label(
            frame_resumen,
            text=resumen_texto,
            font=("Arial", 12, "bold"),
            bg="#f3e5f5",
            fg="#9C27B0"
        ).pack(pady=10)
        
        # Frame para agregar nuevo fiado
        frame_agregar = tk.LabelFrame(
            ventana_fiados,
            text="Agregar Nuevo Fiado",
            font=("Arial", 12, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"],
            padx=15,
            pady=15
        )
        frame_agregar.pack(fill="x", padx=20, pady=(0, 15))
        
        # Campos para nuevo fiado
        tk.Label(frame_agregar, text="Nombre:", font=("Arial", 11), bg=self.colores["blanco"]).grid(row=0, column=0, sticky="w", pady=5)
        entrada_nombre = tk.Entry(frame_agregar, font=("Arial", 11), width=25)
        entrada_nombre.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(frame_agregar, text="Cantidad de popeyos:", font=("Arial", 11), bg=self.colores["blanco"]).grid(row=1, column=0, sticky="w", pady=5)
        entrada_cantidad_fiado = tk.Entry(frame_agregar, font=("Arial", 11), width=25)
        entrada_cantidad_fiado.grid(row=1, column=1, padx=10, pady=5)
        
        label_precio_fiado = tk.Label(frame_agregar, text=f"Precio por unidad: Bs. {self.sistema.precio_venta:.2f}", font=("Arial", 10), bg=self.colores["blanco"], fg=self.colores["gris"])
        label_precio_fiado.grid(row=2, column=0, columnspan=2, sticky="w", pady=5)
        
        def agregar_fiado():
            nombre = entrada_nombre.get().strip()
            try:
                cantidad = int(entrada_cantidad_fiado.get())
            except ValueError:
                messagebox.showerror("Error", "Ingresa una cantidad válida")
                return
            
            if not nombre:
                messagebox.showerror("Error", "Ingresa el nombre de la persona")
                return
            
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                return
            
            if cantidad > self.sistema.cantidad_actual:
                messagebox.showerror("Error", f"No hay suficiente stock. Solo hay {self.sistema.cantidad_actual} popeyos.")
                return
            
            fiado = self.sistema.agregar_fiado(nombre, cantidad)
            if fiado:
                self.sistema.guardar_estado()
                self.actualizar_interfaz()
                messagebox.showinfo("Éxito", f"Se fiaron {cantidad} popeyos a {nombre}\nTotal a pagar: Bs. {fiado.total:.2f}")
                entrada_nombre.delete(0, tk.END)
                entrada_cantidad_fiado.delete(0, tk.END)
                lista_fiados.insert(tk.END, f"#{fiado.id} | {fiado.nombre} | {fiado.cantidad} popeyos | Bs. {fiado.total:.2f} | {fiado.fecha[:10]}")
            else:
                messagebox.showerror("Error", "No se pudo agregar el fiado")
        
        tk.Button(
            frame_agregar,
            text="FIAR",
            font=("Arial", 11, "bold"),
            bg="#9C27B0",
            fg="white",
            relief="raised",
            bd=3,
            padx=20,
            pady=5,
            cursor="hand2",
            command=agregar_fiado
        ).grid(row=3, column=0, columnspan=2, pady=10)
        
        # Lista de fiados pendientes
        frame_lista = tk.LabelFrame(
            ventana_fiados,
            text="Personas que Deben",
            font=("Arial", 12, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["texto"],
            padx=10,
            pady=10
        )
        frame_lista.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        # Scrollbar
        scrollbar = tk.Scrollbar(frame_lista)
        scrollbar.pack(side="right", fill="y")
        
        lista_fiados = tk.Listbox(
            frame_lista,
            font=("Arial", 11),
            height=8,
            yscrollcommand=scrollbar.set,
            selectmode="single"
        )
        lista_fiados.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=lista_fiados.yview)
        
        # Llenar lista con fiados pendientes
        fiados_pendientes = self.sistema.fiados_pendientes
        for fiado in fiados_pendientes:
            lista_fiados.insert(tk.END, f"#{fiado.id} | {fiado.nombre} | {fiado.cantidad} popeyos | Bs. {fiado.total:.2f} | {fiado.fecha[:10]}")
        
        # Botones de acción
        frame_botones = tk.Frame(ventana_fiados, bg=self.colores["blanco"])
        frame_botones.pack(pady=10)
        
        def marcar_pagado():
            seleccion = lista_fiados.curselection()
            if not seleccion:
                messagebox.showwarning("Advertencia", "Selecciona un fiado de la lista")
                return
            
            texto = lista_fiados.get(seleccion[0])
            id_fiado = int(texto.split("|")[0].replace("#", "").strip())
            
            if messagebox.askyesno("Confirmar", "¿Marcar este fiado como PAGADO?"):
                if self.sistema.marcar_fiado_como_pagado(id_fiado):
                    self.sistema.guardar_estado()
                    self.actualizar_interfaz()
                    lista_fiados.delete(seleccion)
                    messagebox.showinfo("Éxito", "Fiado marcado como PAGADO")
                else:
                    messagebox.showerror("Error", "No se pudo marcar como pagado")
        
        def eliminar_fiado():
            seleccion = lista_fiados.curselection()
            if not seleccion:
                messagebox.showwarning("Advertencia", "Selecciona un fiado de la lista")
                return
            
            texto = lista_fiados.get(seleccion[0])
            id_fiado = int(texto.split("|")[0].replace("#", "").strip())
            
            if messagebox.askyesno("Confirmar", "¿Eliminar este fiado? (Los popeyos volverán al stock)"):
                if self.sistema.eliminar_fiado(id_fiado):
                    self.sistema.guardar_estado()
                    self.actualizar_interfaz()
                    lista_fiados.delete(seleccion)
                    messagebox.showinfo("Éxito", "Fiado eliminado")
                else:
                    messagebox.showerror("Error", "No se pudo eliminar")
        
        tk.Button(
            frame_botones,
            text="✓ MARCAR PAGADO",
            font=("Arial", 11, "bold"),
            bg=self.colores["exito"],
            fg="white",
            relief="raised",
            bd=3,
            padx=15,
            pady=8,
            cursor="hand2",
            command=marcar_pagado
        ).pack(side="left", padx=10)
        
        tk.Button(
            frame_botones,
            text="+ AÑADIR MÁS",
            font=("Arial", 11, "bold"),
            bg="#FF9800",
            fg="white",
            relief="raised",
            bd=3,
            padx=15,
            pady=8,
            cursor="hand2",
            command=lambda: [
                ventana_fiados.withdraw(),
                self._ventana_agregar_mas_fiado(ventana_fiados, lista_fiados, fiados_pendientes)
            ]
        ).pack(side="left", padx=10)
        
        tk.Button(
            frame_botones,
            text="✗ ELIMINAR",
            font=("Arial", 11, "bold"),
            bg=self.colores["peligro"],
            fg="white",
            relief="raised",
            bd=3,
            padx=15,
            pady=8,
            cursor="hand2",
            command=eliminar_fiado
        ).pack(side="left", padx=10)
        
        tk.Button(
            frame_botones,
            text="CERRAR",
            font=("Arial", 11),
            bg=self.colores["gris"],
            fg="white",
            relief="raised",
            bd=3,
            padx=15,
            pady=8,
            cursor="hand2",
            command=ventana_fiados.destroy
        ).pack(side="left", padx=10)
    
    def consumo_propio(self):
        """Registra popeyos que uno mismo se come (consumo propio)."""
        # Verificar si hay inventario configurado
        if not hasattr(self.sistema, 'cantidad_inicial') or self.sistema.cantidad_inicial == 0:
            messagebox.showwarning("Sin Configuracion", "Primero debes configurar el inventario\n(Cantidad inicial, precio costo, precio venta)")
            return
        
        # Verificar si hay stock disponible
        if self.sistema.cantidad_actual <= 0:
            messagebox.showwarning("Sin Stock", "No hay popeyos disponibles para registrar consumo propio.")
            return
        
        # Ventana para ingresar cantidad
        ventana_consumo = tk.Toplevel(self.root)
        ventana_consumo.title("Consumo Propio")
        ventana_consumo.geometry("320x280")
        ventana_consumo.resizable(False, False)
        ventana_consumo.configure(bg=self.colores["blanco"])
        ventana_consumo.transient(self.root)
        ventana_consumo.grab_set()
        
        # Centrar ventana
        ventana_consumo.update_idletasks()
        x = (ventana_consumo.winfo_screenwidth() // 2) - (320 // 2)
        y = (ventana_consumo.winfo_screenheight() // 2) - (280 // 2)
        ventana_consumo.geometry(f"320x280+{x}+{y}")
        
        # Título
        tk.Label(
            ventana_consumo,
            text="😋 Consumo Propio",
            font=("Arial", 14, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["primario"]
        ).pack(pady=(15, 10))
        
        # Stock disponible
        stock_label = tk.Label(
            ventana_consumo,
            text=f"Stock disponible: {self.sistema.cantidad_actual} popeyos",
            font=("Arial", 10),
            bg=self.colores["blanco"],
            fg=self.colores["gris"]
        )
        stock_label.pack(pady=5)
        
        # Consumo propio acumulado
        consumo_label = tk.Label(
            ventana_consumo,
            text=f"😋 Total consumido por ti: {self.sistema.consumo_propio} popeyos",
            font=("Arial", 11, "bold"),
            bg=self.colores["blanco"],
            fg=self.colores["alerta"]
        )
        consumo_label.pack(pady=5)
        
        # Campo para cantidad
        tk.Label(
            ventana_consumo,
            text="¿Cuántos popeyos te comiste?",
            font=("Arial", 10),
            bg=self.colores["blanco"],
            fg=self.colores["texto"]
        ).pack(pady=5)
        
        cantidad_var = tk.StringVar(value="1")
        entrada_cantidad = tk.Entry(
            ventana_consumo,
            textvariable=cantidad_var,
            font=("Arial", 12),
            justify="center",
            width=10
        )
        entrada_cantidad.pack(pady=5)
        entrada_cantidad.focus()
        
        def confirmar_consumo():
            try:
                cantidad = int(cantidad_var.get())
                if cantidad <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                    return
                if cantidad > self.sistema.cantidad_actual:
                    messagebox.showerror("Error", f"Solo hay {self.sistema.cantidad_actual} popeyos disponibles")
                    return
                
                # Descontar del stock
                self.sistema.cantidad_actual -= cantidad
                # Incrementar consumo propio
                self.sistema.consumo_propio += cantidad
                
                # Actualizar interfaz
                color_stock = self.colores["exito"] if self.sistema.cantidad_actual > 5 else self.colores["alerta"] if self.sistema.cantidad_actual > 0 else self.colores["peligro"]
                self.label_stock.configure(
                    text=f"Stock: {self.sistema.cantidad_actual}",
                    fg=color_stock
                )
                
                # Guardar cambios
                self.sistema.guardar_estado()
                
                # Cerrar ventana y mostrar confirmación
                ventana_consumo.destroy()
                messagebox.showinfo("Registrado", f"Se registraron {cantidad} popeyos como consumo propio.\nTotal consumido: {self.sistema.consumo_propio}\nStock restante: {self.sistema.cantidad_actual}")
                
            except ValueError:
                messagebox.showerror("Error", "Ingresa un número válido")
        
        # Botones
        botones_frame = tk.Frame(ventana_consumo, bg=self.colores["blanco"])
        botones_frame.pack(pady=15)
        
        tk.Button(
            botones_frame,
            text="Cancelar",
            font=("Arial", 10),
            bg=self.colores["gris"],
            fg=self.colores["blanco"],
            command=ventana_consumo.destroy,
            width=10
        ).pack(side="left", padx=5)
        
        tk.Button(
            botones_frame,
            text="Confirmar",
            font=("Arial", 10, "bold"),
            bg=self.colores["alerta"],
            fg=self.colores["blanco"],
            command=confirmar_consumo,
            width=10
        ).pack(side="left", padx=5)
    
    def agregar_stock(self):
        """Agrega un popeyo al stock actual."""
        if self.sistema.cantidad_inicial == 0:
            messagebox.showwarning("Sin Configuracion", "Primero debes configurar el inventario\n(Cantidad inicial, precio costo, precio venta)")
            return
        
        self.sistema.cantidad_actual += 1
        self.sistema.cantidad_inicial += 1  # También actualiza la cantidad inicial para mantener consistencia
        
        # Actualizar interfaz
        color_stock = self.colores["exito"] if self.sistema.cantidad_actual > 5 else self.colores["alerta"] if self.sistema.cantidad_actual > 0 else self.colores["peligro"]
        self.label_stock.configure(
            text=f"Stock: {self.sistema.cantidad_actual}",
            fg=color_stock
        )
        
        # Guardar cambios
        self.sistema.guardar_estado()
        
        # Mostrar notificación breve
        self.label_stock.after(100, lambda: self.label_stock.configure(fg=self.colores["exito"]))
        self.label_stock.after(300, lambda: self.label_stock.configure(fg=color_stock))
    
    def quitar_stock(self):
        """Quita un popeyo del stock actual (mínimo 0)."""
        if self.sistema.cantidad_inicial == 0:
            messagebox.showwarning("Sin Configuracion", "Primero debes configurar el inventario\n(Cantidad inicial, precio costo, precio venta)")
            return
        
        if self.sistema.cantidad_actual <= 0:
            messagebox.showwarning("Stock Cero", "No hay popeyos para quitar del stock.")
            return
        
        self.sistema.cantidad_actual -= 1
        self.sistema.cantidad_inicial -= 1  # También actualiza la cantidad inicial para mantener consistencia
        
        # Actualizar interfaz
        color_stock = self.colores["exito"] if self.sistema.cantidad_actual > 5 else self.colores["alerta"] if self.sistema.cantidad_actual > 0 else self.colores["peligro"]
        self.label_stock.configure(
            text=f"Stock: {self.sistema.cantidad_actual}",
            fg=color_stock
        )
        
        # Guardar cambios
        self.sistema.guardar_estado()
        
        # Mostrar notificación breve
        self.label_stock.after(100, lambda: self.label_stock.configure(fg=self.colores["peligro"]))
        self.label_stock.after(300, lambda: self.label_stock.configure(fg=color_stock))
    
    def actualizar_interfaz(self):
        """Actualiza todos los elementos de la interfaz."""
        # Stock
        color_stock = self.colores["exito"] if self.sistema.cantidad_actual > 5 else self.colores["alerta"] if self.sistema.cantidad_actual > 0 else self.colores["peligro"]
        self.label_stock.configure(
            text=f"Stock: {self.sistema.cantidad_actual}",
            fg=color_stock
        )
        
        # Precio
        self.label_precio.configure(text=f"Precio: Bs. {self.sistema.precio_venta:.2f}")
        
        # Datos del inventario
        if self.sistema.cantidad_inicial > 0:
            self.label_cantidad_inicial.configure(
                text=f"Cantidad Inicial: {self.sistema.cantidad_inicial}"
            )
            self.label_precio_costo.configure(
                text=f"Precio Costo: Bs. {self.sistema.precio_costo:.2f}"
            )
            self.label_precio_venta_dato.configure(
                text=f"Precio Venta: Bs. {self.sistema.precio_venta:.2f}"
            )
            # Ganancia por unidad (costo_por_unidad = precio_costo / cantidad_inicial)
            costo_por_unidad = self.sistema.precio_costo / self.sistema.cantidad_inicial if self.sistema.cantidad_inicial > 0 else 0
            ganancia_unidad = self.sistema.precio_venta - costo_por_unidad
            self.label_ganancia_unidad_dato.configure(
                text=f"Ganancia/Unidad: Bs. {ganancia_unidad:.2f}",
                fg=self.colores["exito"] if ganancia_unidad > 0 else self.colores["peligro"]
            )
        
        # Estadísticas
        self.label_vendidos.configure(text=str(self.sistema.cantidad_vendida))
        self.label_ganancia_unidad.configure(text=f"Bs. {self.sistema.precio_venta - self.sistema.precio_costo:.2f}")
        self.label_total_ventas.configure(text=f"Bs. {self.sistema.total_ventas:.2f}")
        self.label_ganancia_total.configure(text=f"Bs. {self.sistema.ganancia_total:.2f}")
        self.label_invertido.configure(text=f"Bs. {self.sistema.costo_total_invertido:.2f}")
        self.label_ganancia_esperada.configure(text=f"Bs. {self.sistema.ganancia_esperada:.2f}")
        
        # Estadísticas de fiados
        self.label_fiados_total.configure(text=f"Bs. {self.sistema.total_fiados_pendientes:.2f}")
        self.label_fiados_cantidad.configure(text=str(self.sistema.cantidad_fiados_pendientes))
        
        # Estadísticas de consumo propio
        self.label_consumo_propio.configure(text=str(self.sistema.consumo_propio))
        
        # Panel de fuga
        if self.sistema.hay_fuga:
            self.frame_fuga.configure(bg=self.colores["peligro"])
            self.label_fuga.configure(
                bg=self.colores["peligro"],
                text=f"ALERTA! Fuga detectada: {self.sistema.popeyos_faltantes} popeyos faltantes"
            )
        else:
            self.frame_fuga.configure(bg=self.colores["exito"])
            self.label_fuga.configure(
                bg=self.colores["exito"],
                text="Inventario Sin Fugas"
            )
        
        # Validación de ganancias
        estado_ganancias = self.sistema.estado_ganancias
        if "CORRECTAS" in estado_ganancias:
            self.label_validacion.configure(
                text=f"Estado de Ganancias: {estado_ganancias}",
                fg=self.colores["exito"]
            )
        elif "Sin ventas" in estado_ganancias:
            self.label_validacion.configure(
                text=f"Estado de Ganancias: {estado_ganancias}",
                fg=self.colores["gris"]
            )
        else:
            self.label_validacion.configure(
                text=f"Estado de Ganancias: {estado_ganancias}",
                fg=self.colores["peligro"]
            )
        
        # Historial ahora se ve desde el botón "📋 HISTORIAL"
    
    def mostrar_estado_inicial(self):
        """Muestra el estado inicial de la interfaz."""
        self.label_stock.configure(text="Stock: -", fg=self.colores["gris"])
        self.label_precio.configure(text="Precio: Bs. 0.00")
        
        # Datos del inventario en estado inicial
        self.label_cantidad_inicial.configure(text="Cantidad Inicial: -")
        self.label_precio_costo.configure(text="Precio Costo: Bs. 0.00")
        self.label_precio_venta_dato.configure(text="Precio Venta: Bs. 0.00")
        self.label_ganancia_unidad_dato.configure(text="Ganancia/Unidad: Bs. 0.00", fg=self.colores["exito"])
        
        # Estadísticas
        self.label_vendidos.configure(text="0")
        self.label_ganancia_unidad.configure(text="Bs. 0.00")
        self.label_total_ventas.configure(text="Bs. 0.00")
        self.label_ganancia_total.configure(text="Bs. 0.00")
        self.label_invertido.configure(text="Bs. 0.00")
        self.label_ganancia_esperada.configure(text="Bs. 0.00")
        self.label_fiados_total.configure(text="Bs. 0.00")
        self.label_fiados_cantidad.configure(text="0")
        self.label_consumo_propio.configure(text="0")
        self.frame_fuga.configure(bg=self.colores["exito"])
        self.label_fuga.configure(bg=self.colores["exito"], text="Sistema Listo para Configurar")
        self.label_validacion.configure(text="Estado de Ganancias: Sin ventas registradas", fg=self.colores["gris"])
    
    def guardar_datos(self):
        """Guarda los datos del sistema."""
        if not self.sistema_inicializado:
            messagebox.showwarning("Advertencia", "Primero debes configurar el sistema.")
            return
        
        self.sistema.guardar_estado()
        messagebox.showinfo("Exito", "Datos guardados exitosamente!")
    
    def generar_reporte(self):
        """Genera y muestra un reporte."""
        if not self.sistema_inicializado:
            messagebox.showwarning("Advertencia", "No hay datos para generar reporte. Configura el sistema primero.")
            return
        
        reporte = self.sistema.generar_reporte()
        # Reemplazar $ con Bs. en el reporte
        reporte = reporte.replace("$", "Bs.")
        
        # Mostrar en ventana nueva
        ventana_reporte = tk.Toplevel(self.root)
        ventana_reporte.title("Reporte del Sistema")
        ventana_reporte.geometry("650x550")
        
        texto_reporte = scrolledtext.ScrolledText(
            ventana_reporte,
            font=("Courier", 11),
            wrap="word",
            padx=20,
            pady=20
        )
        texto_reporte.pack(fill="both", expand=True)
        texto_reporte.insert("1.0", reporte)
        texto_reporte.configure(state="disabled")
        
        # Botón cerrar
        tk.Button(
            ventana_reporte,
            text="Cerrar",
            font=("Arial", 10),
            command=ventana_reporte.destroy
        ).pack(pady=10)
    
    def reset_todo(self):
        """Resetea todo excepto el historial de ventas y stock actual."""
        stock_actual = self.sistema.cantidad_actual
        confirmacion = messagebox.askyesno(
            "Resetear Todo (Excepto Historial)",
            "RESETEAR TODO?\n\nSe borrara:\n- Precio de costo\n- Precio de venta\n- Todas las ventas registradas\n- Estadisticas (vendidos, ganancias, etc.)\n- Campos de entrada\n\nSe preservara:\n- Stock actual ({stock_actual} popeyos)\n- Historial de ventas\n\nPodras ingresar nuevos datos y continuar.\n\nContinuar?".format(stock_actual=stock_actual)
        )
        
        if confirmacion:
            # Resetear ventas y precios en el modelo (preserva stock)
            self.sistema.reiniciar_ventas_y_precios()
            
            # Limpiar TODOS los campos de entrada
            self.entrada_cantidad.delete(0, tk.END)
            self.entrada_costo.delete(0, tk.END)
            self.entrada_venta.delete(0, tk.END)
            
            # NOTA: La tabla de historial se mantiene intacta (no se borra)
            
            # Resetear todas las estadisticas a cero
            self.label_vendidos.configure(text="0")
            self.label_ganancia_unidad.configure(text="Bs. 0.00")
            self.label_total_ventas.configure(text="Bs. 0.00")
            self.label_ganancia_total.configure(text="Bs. 0.00")
            self.label_invertido.configure(text="Bs. 0.00")
            self.label_ganancia_esperada.configure(text="Bs. 0.00")
            self.label_fiados_total.configure(text="Bs. 0.00")
            self.label_fiados_cantidad.configure(text="0")
            self.label_consumo_propio.configure(text="0")
            
            # Actualizar el label de stock (ya existe, se mantiene)
            self.label_stock.configure(
                text=f"Stock: {stock_actual}",
                fg=self.colores["exito"] if stock_actual > 5 else self.colores["alerta"] if stock_actual > 0 else self.colores["peligro"]
            )
            
            # Guardar el estado para preservar los cambios
            self.sistema.guardar_estado()
            
            messagebox.showinfo("Exito", 
                f"Todo ha sido reseteado.\n\n"
                f"Se preservo:\n"
                f"• Stock: {stock_actual} popeyos\n"
                f"• Historial de ventas\n\n"
                f"Ahora puedes ingresar nuevos datos.")
    
    def reiniciar_sistema(self):
        """Reinicia el sistema después de confirmar (borra todo incluido historial)."""
        if not self.sistema_inicializado:
            messagebox.showwarning("Advertencia", "El sistema no ha sido configurado todavia.")
            return
        
        confirmacion = messagebox.askyesno(
            "Confirmar Reinicio Total",
            "Estas seguro de reiniciar el sistema?\n\nEsto eliminara:\n- Todas las ventas registradas\n- El historial completo\n- El stock actual\n\nEsta accion no se puede deshacer."
        )
        
        if confirmacion:
            self.sistema.reiniciar()
            self.sistema_inicializado = False
            
            # Limpiar campos
            self.entrada_cantidad.delete(0, tk.END)
            self.entrada_costo.delete(0, tk.END)
            self.entrada_venta.delete(0, tk.END)
            
            # Historial se maneja desde el botón "📋 HISTORIAL"
            
            # Restaurar botón inicializar
            self.boton_inicializar.configure(
                text="GUARDAR Y COMENZAR",
                bg=self.colores["exito"]
            )
            
            # Deshabilitar botón vender
            self.boton_vender.configure(
                bg=self.colores["gris"],
                state="disabled"
            )
            
            self.mostrar_estado_inicial()
            messagebox.showinfo("Exito", "Sistema reiniciado!\nIngresa nuevos datos para comenzar.")
    
    def resetear_inventario(self):
        """Resetea todo el inventario y ventas a cero."""
        if not self.sistema_inicializado:
            messagebox.showwarning("Advertencia", "Primero debes configurar el sistema.")
            return
        
        # Confirmar antes de resetear
        confirmacion = messagebox.askyesno(
            "Confirmar Reset Total",
            "RESETEAR TODO?\n\n"
            "Esta accion pondra en cero:\n"
            "• Inventario (stock)\n"
            "• Todas las ventas\n"
            "• Precios de costo y venta\n"
            "• Historial completo\n"
            "• Todas las estadisticas\n\n"
            "Esta accion no se puede deshacer.\n\n"
            "Continuar?"
        )
        
        if confirmacion:
            # Resetear todo en el modelo
            self.sistema.reiniciar()
            self.sistema.guardar_estado()
            
            # Limpiar TODOS los campos de entrada
            self.entrada_cantidad.delete(0, tk.END)
            self.entrada_costo.delete(0, tk.END)
            self.entrada_venta.delete(0, tk.END)
            
            # Resetear todas las estadisticas a cero
            self.label_vendidos.configure(text="0")
            self.label_ganancia_unidad.configure(text="Bs. 0.00")
            self.label_total_ventas.configure(text="Bs. 0.00")
            self.label_ganancia_total.configure(text="Bs. 0.00")
            self.label_invertido.configure(text="Bs. 0.00")
            self.label_ganancia_esperada.configure(text="Bs. 0.00")
            self.label_fiados_total.configure(text="Bs. 0.00")
            self.label_fiados_cantidad.configure(text="0")
            self.label_consumo_propio.configure(text="0")
            
            # Actualizar label de stock a cero
            self.label_stock.configure(
                text="Stock: 0",
                fg=self.colores["peligro"]
            )
            
            # Deshabilitar boton de vender
            self.boton_vender.configure(
                bg=self.colores["gris"],
                fg="white",
                state="disabled"
            )
            
            # Limpiar la tabla de historial
            for item in self.tabla_historial.get_children():
                self.tabla_historial.delete(item)
            
            # Actualizar interfaz
            self.actualizar_interfaz()
            
            messagebox.showinfo(
                "Exito",
                "Todo ha sido reseteado.\n\n"
                "El sistema esta en cero:\n"
                "• Inventario: 0 popeyos\n"
                "• Ventas: 0\n"
                "• Ganancias: Bs. 0.00\n\n"
                "Debes configurar el sistema nuevamente."
            )
    
    def ejecutar(self):
        """Ejecuta la aplicación."""
        self.root.mainloop()


# Punto de entrada
if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazPopeyos(root)
    app.ejecutar()
