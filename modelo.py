"""
Modelo de datos para el sistema de control de Popeyos.
Gestiona el inventario, ventas, costos y detección de fugas.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
import json
import os


@dataclass
class Venta:
    """Representa una venta individual de un popeye."""
    id: int
    fecha: str
    precio_venta: float
    ganancia: float
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "fecha": self.fecha,
            "precio_venta": self.precio_venta,
            "ganancia": self.ganancia
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Venta":
        return cls(
            id=data["id"],
            fecha=data["fecha"],
            precio_venta=data["precio_venta"],
            ganancia=data["ganancia"]
        )


@dataclass
class Fiado:
    """Representa una venta fiada de popeyos."""
    id: int
    nombre: str
    cantidad: int
    precio_unitario: float
    total: float
    fecha: str
    pagado: bool = False
    
    @property
    def debe(self) -> float:
        """Cantidad que debe (total si no ha pagado)."""
        return self.total if not self.pagado else 0.0
    
    @property
    def cantidad_deuda(self) -> int:
        """Cantidad de popeyos que debe (si no ha pagado)."""
        return self.cantidad if not self.pagado else 0
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "cantidad": self.cantidad,
            "precio_unitario": self.precio_unitario,
            "total": self.total,
            "fecha": self.fecha,
            "pagado": self.pagado
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Fiado":
        return cls(
            id=data["id"],
            nombre=data["nombre"],
            cantidad=data["cantidad"],
            precio_unitario=data["precio_unitario"],
            total=data["total"],
            fecha=data["fecha"],
            pagado=data.get("pagado", False)
        )


@dataclass
class ControlPopeyos:
    """
    Sistema de control de inventario y ventas de Popeyos.
    """
    cantidad_inicial: int = 0
    precio_costo: float = 0.0
    precio_venta: float = 0.0
    cantidad_actual: int = 0
    ventas: List[Venta] = field(default_factory=list)
    historial: List[Venta] = field(default_factory=list)  # Historial permanente
    id_venta_actual: int = 1
    fiados: List[Fiado] = field(default_factory=list)  # Lista de ventas fiadas
    id_fiado_actual: int = 1  # ID para próximos fiados
    consumo_propio: int = 0  # Cantidad de popeyos consumidos por uno mismo
    
    def __post_init__(self):
        if self.cantidad_inicial > 0 and self.cantidad_actual == 0:
            self.cantidad_actual = self.cantidad_inicial
    
    @property
    def cantidad_vendida(self) -> int:
        """Cantidad total de popeyos vendidos."""
        return len(self.ventas)
    
    @property
    def ganancia_total(self) -> float:
        """
        Ganancia total de todas las ventas.
        Fórmula: Ganancia = (Cantidad Vendida × Precio Venta) - Costo Total
        """
        total_ingresos = sum(v.precio_venta for v in self.ventas)
        return total_ingresos - self.precio_costo
    
    @property
    def total_ventas(self) -> float:
        """Total de dinero recibido por ventas (Cantidad Vendida × Precio Venta)."""
        return sum(v.precio_venta for v in self.ventas)
    
    @property
    def costo_total_invertido(self) -> float:
        """Costo total invertido (es el precio de costo que ingresaste)."""
        # El precio de costo es el total invertido (no se multiplica por cantidad)
        return self.precio_costo
    
    @property
    def ganancia_esperada(self) -> float:
        """
        Ganancia esperada según popeyos vendidos.
        Fórmula: Ganancia = (Cantidad Vendida × Precio Venta) - Costo Total
        """
        return (self.cantidad_vendida * self.precio_venta) - self.precio_costo
    
    @property
    def cantidad_esperada(self) -> int:
        """Cantidad esperada de popeyos restantes según ventas."""
        return self.cantidad_inicial - self.cantidad_vendida
    
    @property
    def hay_fuga(self) -> bool:
        """Verifica si hay una fuga de popeyos."""
        return self.cantidad_actual < self.cantidad_esperada
    
    @property
    def popeyos_faltantes(self) -> int:
        """Cantidad de popeyos que faltan (fuga)."""
        if self.hay_fuga:
            return self.cantidad_esperada - self.cantidad_actual
        return 0
    
    @property
    def estado_ganancias(self) -> str:
        """Valida si las ganancias son correctas."""
        if len(self.ventas) == 0:
            return "Sin ventas registradas"
        
        diferencia = abs(self.ganancia_total - self.ganancia_esperada)
        if diferencia < 0.01:  # Tolerancia para errores de punto flotante
            return "✓ CORRECTAS"
        elif self.ganancia_total > self.ganancia_esperada:
            return f"⚠ EXCESO: Hay Bs. {self.ganancia_total - self.ganancia_esperada:.2f} extra"
        else:
            return f"⚠ DEFICIT: Faltan Bs. {self.ganancia_esperada - self.ganancia_total:.2f}"
    
    def vender_popeyo(self) -> Optional[Venta]:
        """
        Registra la venta de un popeye.
        Retorna la venta creada o None si no hay popeyos disponibles.
        """
        if self.cantidad_actual <= 0:
            return None
        
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        venta = Venta(
            id=self.id_venta_actual,
            fecha=fecha,
            precio_venta=self.precio_venta,
            ganancia=self.precio_venta  # La ganancia real se calcula con la fórmula global
        )
        
        self.ventas.append(venta)
        self.historial.append(venta)  # Agregar al historial permanente
        self.cantidad_actual -= 1
        self.id_venta_actual += 1
        
        return venta
    
    def inicializar(self, cantidad: int, costo: float, venta: float) -> None:
        """Inicializa el sistema con los datos del formulario."""
        self.cantidad_inicial = cantidad
        self.precio_costo = costo
        self.precio_venta = venta
        self.cantidad_actual = cantidad
        self.ventas = []
        self.id_venta_actual = 1
    
    def reiniciar(self) -> None:
        """Reinicia todos los valores del sistema (borra todo incluido historial)."""
        self.cantidad_inicial = 0
        self.precio_costo = 0.0
        self.precio_venta = 0.0
        self.cantidad_actual = 0
        self.ventas = []
        self.historial = []  # También borra el historial
        self.id_venta_actual = 1
        self.fiados = []  # También borra los fiados
        self.id_fiado_actual = 1
    
    def reiniciar_ventas_y_precios(self) -> None:
        """
        Reinicia solo ventas y precios, preservando el stock actual.
        Útil para cuando quieres reiniciar el conteo de ventas pero mantener la mercancía.
        """
        self.precio_costo = 0.0
        self.precio_venta = 0.0
        self.ventas = []
        self.id_venta_actual = 1
    
    # ============== MÉTODOS PARA FIADOS ==============
    
    @property
    def fiados_pendientes(self) -> List[Fiado]:
        """Lista de fiados que aún no han sido pagados."""
        return [f for f in self.fiados if not f.pagado]
    
    @property
    def total_fiados_pendientes(self) -> float:
        """Total de dinero que le deben (suma de fiados no pagados)."""
        return sum(f.total for f in self.fiados if not f.pagado)
    
    @property
    def cantidad_fiados_pendientes(self) -> int:
        """Cantidad de popeyos fiados que aún no han sido pagados."""
        return sum(f.cantidad for f in self.fiados if not f.pagado)
    
    def agregar_fiado(self, nombre: str, cantidad: int) -> Optional[Fiado]:
        """
        Registra un nuevo fiado.
        
        Args:
            nombre: Nombre de la persona que debe
            cantidad: Cantidad de popeyos fiados
            
        Returns:
            El Fiado creado o None si no hay stock suficiente
        """
        if cantidad <= 0:
            return None
        
        if cantidad > self.cantidad_actual:
            return None  # No hay suficiente stock
        
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        total = cantidad * self.precio_venta
        
        fiado = Fiado(
            id=self.id_fiado_actual,
            nombre=nombre,
            cantidad=cantidad,
            precio_unitario=self.precio_venta,
            total=total,
            fecha=fecha,
            pagado=False
        )
        
        self.fiados.append(fiado)
        self.cantidad_actual -= cantidad  # Descontar del stock
        self.id_fiado_actual += 1
        
        return fiado
    
    def marcar_fiado_como_pagado(self, id_fiado: int) -> bool:
        """
        Marca un fiado como pagado.
        
        Args:
            id_fiado: ID del fiado a marcar como pagado
            
        Returns:
            True si se marcó correctamente, False si no se encontró
        """
        for fiado in self.fiados:
            if fiado.id == id_fiado and not fiado.pagado:
                fiado.pagado = True
                # Registrar como venta pagada
                fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                venta = Venta(
                    id=self.id_venta_actual,
                    fecha=fecha,
                    precio_venta=fiado.total,
                    ganancia=fiado.total - (fiado.cantidad * (self.precio_costo / self.cantidad_inicial if self.cantidad_inicial > 0 else 0))
                )
                self.ventas.append(venta)
                self.historial.append(venta)
                self.id_venta_actual += 1
                return True
        return False
    
    def eliminar_fiado(self, id_fiado: int) -> bool:
        """
        Elimina un fiado (y devuelve los popeyos al stock).
        
        Args:
            id_fiado: ID del fiado a eliminar
            
        Returns:
            True si se eliminó correctamente, False si no se encontró
        """
        for i, fiado in enumerate(self.fiados):
            if fiado.id == id_fiado:
                if not fiado.pagado:
                    self.cantidad_actual += fiado.cantidad  # Devolver al stock
                self.fiados.pop(i)
                return True
        return False
    
    def agregar_mas_a_fiado(self, id_fiado: int, cantidad_adicional: int) -> Optional[Fiado]:
        """
        Añade más popeyos fiados a un fiado existente.
        
        Args:
            id_fiado: ID del fiado al que se le añadirán popeyos
            cantidad_adicional: Cantidad de popeyos adicionales a fiado
            
        Returns:
            El Fiado actualizado o None si no se encontró o no hay stock
        """
        if cantidad_adicional <= 0:
            return None
        
        if cantidad_adicional > self.cantidad_actual:
            return None  # No hay suficiente stock
        
        for fiado in self.fiados:
            if fiado.id == id_fiado and not fiado.pagado:
                # Actualizar el fiado existente
                fiado.cantidad += cantidad_adicional
                fiado.total = fiado.cantidad * self.precio_venta
                
                # Descontar del stock
                self.cantidad_actual -= cantidad_adicional
                
                return fiado
        
        return None
    
    def recomendar_precio_venta(self, cantidad: int, precio_costo: float, precio_venta_anterior: float = 0) -> dict:
        """
        Recomienda el precio de venta óptimo por unidad.
        
        El precio_costo es el COSTO TOTAL de toda la compra.
        Ejemplo: 40 popeyos a 1000 Bs = costo por unidad de 25 Bs
        
        Si se proporciona precio_venta_anterior, hace una comparación completa
        mostrando el impacto del cambio de precio.
        
        Returns:
            dict con recomendación de precio por unidad y opciones de venta
        """
        if cantidad <= 0 or precio_costo <= 0:
            return {
                "precio_recomendado": 0,
                "margen_porcentaje": 0,
                "ganancia_por_unidad": 0,
                "ganancia_total_estimada": 0,
                "costo_por_unidad": 0,
                "mensaje": "Ingresa cantidad y precio de costo válidos",
                "opciones_precios": [],
                "comparacion": None
            }
        
        # Calcular costo POR UNIDAD
        costo_por_unidad = precio_costo / cantidad
        
        # Análisis basado en cantidad para ajustar markup
        if cantidad >= 100:
            margen_base = 0.15
            categoria = "mayorista"
        elif cantidad >= 50:
            margen_base = 0.25
            categoria = "semi-mayorista"
        elif cantidad >= 20:
            margen_base = 0.35
            categoria = "detal"
        else:
            margen_base = 0.50
            categoria = "exprés"
        
        # Generar opciones de precios (múltiplos de 5 para más flexibilidad)
        opciones_precios = []
        precios_base = [30, 40, 50, 55, 60, 65, 70, 75, 80, 85, 90, 100, 110, 120]
        
        for precio in precios_base:
            if precio >= costo_por_unidad:
                ganancia_unidad = precio - costo_por_unidad
                margen = (ganancia_unidad / costo_por_unidad) * 100
                # Fórmula: Ganancia = (Cantidad × Precio) - Costo Total
                ganancia_total = (precio * cantidad) - precio_costo
                opciones_precios.append({
                    "precio": precio,
                    "ganancia_unidad": round(ganancia_unidad, 2),
                    "margen": round(margen, 1),
                    "ganancia_total": round(ganancia_total, 2)
                })
        
        # Si hay precio anterior, crear comparación detallada
        comparacion = None
        mejor_opcion = None
        
        if precio_venta_anterior > 0 and precio_venta_anterior != precio_costo:
            # Calcular situación anterior
            # Fórmula: Ganancia = (Cantidad × Precio) - Costo Total
            ganancia_anterior_total = (precio_venta_anterior * cantidad) - precio_costo
            
            # Encontrar mejor opción que mejore o mantenga la ganancia total anterior
            # Buscar opciones que den al menos la misma ganancia total
            opciones_validas = [op for op in opciones_precios if op["ganancia_total"] >= ganancia_anterior_total * 0.9]
            
            if opciones_validas:
                # Elegir la opción con mejor margen que sea razonable (no más de 50% arriba)
                precio_max = precio_venta_anterior * 1.5
                opciones_razonables = [op for op in opciones_validas if op["precio"] <= precio_max]
                if opciones_razonables:
                    mejor_opcion = min(opciones_razonables, key=lambda x: abs(x["margen"] - 50))
                else:
                    mejor_opcion = opciones_validas[0]
            else:
                # Si no hay opción que mantenga el margen, sugerir la más cercana
                mejor_opcion = opciones_precios[0] if opciones_precios else None
            
            # Crear comparacion
            if mejor_opcion:
                diferencia_precio = mejor_opcion["precio"] - precio_venta_anterior
                diferencia_ganancia = mejor_opcion["ganancia_total"] - ganancia_anterior_total
                
                comparacion = {
                    "precio_anterior": precio_venta_anterior,
                    "ganancia_anterior_total": round(ganancia_anterior_total, 2),
                    "precio_nuevo": mejor_opcion["precio"],
                    "ganancia_nueva_total": mejor_opcion["ganancia_total"],
                    "diferencia_precio": round(diferencia_precio, 2),
                    "diferencia_ganancia": round(diferencia_ganancia, 2),
                    "aumento_porcentual": round((diferencia_precio / precio_venta_anterior) * 100, 1) if precio_venta_anterior > 0 else 0,
                    "mensaje_comparacion": (
                        f"📈 COMPARACIÓN:\n"
                        f"• Precio anterior: Bs. {precio_venta_anterior:.0f}\n"
                        f"• Precio nuevo sugerido: Bs. {mejor_opcion['precio']:.0f}\n"
                        f"• Aumento: Bs. {diferencia_precio:.0f} ({diferencia_precio/precio_venta_anterior*100:.0f}%)\n\n"
                        f"💰 GANANCIAS TOTALES ({cantidad} unidades):\n"
                        f"• Antes: Bs. {ganancia_anterior_total:.0f}\n"
                        f"• Ahora: Bs. {mejor_opcion['ganancia_total']:.0f}\n"
                        f"• Diferencia: {'+' if diferencia_ganancia >= 0 else ''}Bs. {diferencia_ganancia:.0f}"
                    )
                }
        else:
            # Sin precio anterior, usar el método original
            margen_final = max(0.10, min(0.60, margen_base))
            precio_recomendado = costo_por_unidad * (1 + margen_final)
            precio_recomendado = round(precio_recomendado / 5) * 5
            
            if precio_recomendado not in [op["precio"] for op in opciones_precios]:
                ganancia_unidad = precio_recomendado - costo_por_unidad
                margen = (ganancia_unidad / costo_por_unidad) * 100
                # Fórmula: Ganancia = (Cantidad × Precio) - Costo Total
                ganancia_total = (precio_recomendado * cantidad) - precio_costo
                opciones_precios.append({
                    "precio": precio_recomendado,
                    "ganancia_unidad": round(ganancia_unidad, 2),
                    "margen": round(margen, 1),
                    "ganancia_total": round(ganancia_total, 2)
                })
            
            opciones_precios.sort(key=lambda x: x["precio"])
            mejor_opcion = min(opciones_precios, key=lambda x: abs(x["margen"] - 50)) if opciones_precios else opciones_precios[0] if opciones_precios else None
        
        if not mejor_opcion and opciones_precios:
            mejor_opcion = opciones_precios[0]
        
        # Mensaje explicativo mejorado
        if comparacion:
            mensaje = (
                f"📊 Análisis:\n"
                f"• Costo total: Bs. {precio_costo:.2f}\n"
                f"• Cantidad: {cantidad} popeyos\n"
                f"• Costo por unidad: Bs. {costo_por_unidad:.2f}\n\n"
                f"💰 Recomendación:\n"
                f"Para mantener buenas ganancias con {cantidad} unidades,\n"
                f"recomendamos vender a Bs. {mejor_opcion['precio']:.0f} por popeye.\n"
                f"Ganancia: Bs. {mejor_opcion['ganancia_unidad']:.2f}/unidad\n"
                f"({mejor_opcion['margen']:.0f}% de margen)"
            )
        else:
            mensaje = (
                f"📊 Análisis:\n"
                f"• Costo total: Bs. {precio_costo:.2f}\n"
                f"• Cantidad: {cantidad} popeyos\n"
                f"• Costo por unidad: Bs. {costo_por_unidad:.2f}\n\n"
                f"💰 Recomendación:\n"
                f"Basado en {cantidad} unidades, recomendamos\n"
                f"vender cada popeye a Bs. {mejor_opcion['precio']:.0f}\n"
                f"Ganancia: Bs. {mejor_opcion['ganancia_unidad']:.2f}/unidad\n"
                f"({mejor_opcion['margen']:.0f}% de margen)"
            )
        
        return {
            "precio_recomendado": mejor_opcion["precio"] if mejor_opcion else 0,
            "margen_porcentaje": mejor_opcion["margen"] if mejor_opcion else 0,
            "ganancia_por_unidad": mejor_opcion["ganancia_unidad"] if mejor_opcion else 0,
            "ganancia_total_estimada": mejor_opcion["ganancia_total"] if mejor_opcion else 0,
            "costo_por_unidad": round(costo_por_unidad, 2),
            "costo_total": precio_costo,
            "categoria": categoria,
            "mensaje": mensaje,
            "opciones_precios": opciones_precios,
            "comparacion": comparacion
        }
    
    def analizar_impacto_cambio_precio(self, cantidad: int, precio_costo_anterior: float, 
                                        precio_costo_nuevo: float, precio_venta_actual: float) -> dict:
        """
        Analiza el impacto de un cambio en el precio de costo y recomienda ajustes.
        
        Returns:
            dict con análisis detallado y recomendaciones
        """
        if cantidad <= 0 or precio_costo_nuevo <= 0:
            return {"error": "Datos inválidos"}
        
        costo_unit_anterior = precio_costo_anterior / cantidad if precio_costo_anterior > 0 else 0
        costo_unit_nuevo = precio_costo_nuevo / cantidad
        
        ganancia_actual = (precio_venta_actual * cantidad) - precio_costo_anterior if precio_costo_anterior > 0 else 0
        ganancia_si_no_cambia = (precio_venta_actual * cantidad) - precio_costo_nuevo
        
        diferencia_ganancia = ganancia_si_no_cambia - ganancia_actual
        
        # Calcular precio mínimo para mantener la misma ganancia
        # Ganancia = (cantidad * precio_venta) - costo_total
        # Si queremos mantener la misma ganancia_actual:
        # ganancia_actual = (cantidad * precio_minimo) - precio_costo_nuevo
        # precio_minimo = (ganancia_actual + precio_costo_nuevo) / cantidad
        precio_minimo = (ganancia_actual + precio_costo_nuevo) / cantidad
        
        # Redondear a múltiplos de 5
        precio_minimo = round(precio_minimo / 5) * 5
        
        # Opciones de precios recomendados
        opciones = []
        for incremento in [0, 5, 10]:
            precio_opcion = precio_minimo + incremento
            if precio_opcion > costo_unit_nuevo:
                ganancia_opcion = (precio_opcion * cantidad) - precio_costo_nuevo
                margen = ((precio_opcion - costo_unit_nuevo) / costo_unit_nuevo) * 100
                opciones.append({
                    "precio": round(precio_opcion),
                    "ganancia_total": round(ganancia_opcion, 2),
                    "margen": round(margen, 1),
                    "vs_actual": round(ganancia_opcion - ganancia_actual, 2)
                })
        
        return {
            "costo_unit_anterior": round(costo_unit_anterior, 2),
            "costo_unit_nuevo": round(costo_unit_nuevo, 2),
            "aumento_costo": round(precio_costo_nuevo - precio_costo_anterior, 2),
            "aumento_costo_porcentual": round(((precio_costo_nuevo - precio_costo_anterior) / precio_costo_anterior) * 100, 1) if precio_costo_anterior > 0 else 0,
            "precio_venta_actual": precio_venta_actual,
            "ganancia_actual": round(ganancia_actual, 2),
            "ganancia_si_no_cambia": round(ganancia_si_no_cambia, 2),
            "perdida_si_no_cambia": round(diferencia_ganancia, 2),
            "precio_minimo_recomendado": precio_minimo,
            "opciones": opciones,
            "recomendacion_final": (
                f"⚠️ IMPACTO DEL CAMBIO:\n"
                f"Tu costo aumentó de Bs. {costo_unit_anterior:.0f} a Bs. {costo_unit_nuevo:.0f} por unidad.\n"
                f"Esto representa un aumento del {((precio_costo_nuevo - precio_costo_anterior) / precio_costo_anterior) * 100:.0f}%.\n\n"
                f"💰 Efecto en ganancias ({cantidad} unidades):\n"
                f"• Ganancia actual: Bs. {ganancia_actual:.0f}\n"
                f"• Ganancia si no cambias precio: Bs. {ganancia_si_no_cambia:.0f}\n"
                f"• PERDERÍAS: Bs. {abs(diferencia_ganancia):.0f}\n\n"
                f"✅ RECOMENDACIÓN:\n"
                f"Precio mínimo para mantener ganancias: Bs. {precio_minimo:.0f}\n"
                f"Precio sugerido para mejorar: Bs. {precio_minimo + 5:.0f}"
            )
        }
    
    def resetear_inventario(self, nueva_cantidad: int) -> None:
        """
        Resetea el inventario cuando se acaba y compras nuevo paquete.
        Agrega la nueva cantidad al stock y permite continuar vendiendo.
        """
        if nueva_cantidad <= 0:
            return
        
        self.cantidad_inicial += nueva_cantidad
        self.cantidad_actual += nueva_cantidad
    
    def guardar_estado(self, ruta: str = "datos_popeyos.json") -> None:
        """Guarda el estado actual en un archivo JSON."""
        datos = {
            "cantidad_inicial": self.cantidad_inicial,
            "precio_costo": self.precio_costo,
            "precio_venta": self.precio_venta,
            "cantidad_actual": self.cantidad_actual,
            "ventas": [v.to_dict() for v in self.ventas],
            "historial": [v.to_dict() for v in self.historial],
            "id_venta_actual": self.id_venta_actual,
            "fiados": [f.to_dict() for f in self.fiados],
            "id_fiado_actual": self.id_fiado_actual,
            "consumo_propio": self.consumo_propio
        }
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)
    
    def cargar_estado(self, ruta: str = "datos_popeyos.json") -> bool:
        """Carga el estado desde un archivo JSON. Retorna True si existe."""
        if not os.path.exists(ruta):
            return False
        
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                datos = json.load(f)
            
            self.cantidad_inicial = datos["cantidad_inicial"]
            self.precio_costo = datos["precio_costo"]
            self.precio_venta = datos["precio_venta"]
            self.cantidad_actual = datos["cantidad_actual"]
            self.ventas = [Venta.from_dict(v) for v in datos["ventas"]]
            # Cargar historial (para compatibilidad con archivos antiguos)
            self.historial = [Venta.from_dict(v) for v in datos.get("historial", datos["ventas"])]
            self.id_venta_actual = datos["id_venta_actual"]
            # Cargar fiados (para compatibilidad con archivos antiguos)
            self.fiados = [Fiado.from_dict(f) for f in datos.get("fiados", [])]
            self.id_fiado_actual = datos.get("id_fiado_actual", 1)
            # Cargar consumo propio (para compatibilidad con archivos antiguos)
            self.consumo_propio = datos.get("consumo_propio", 0)
            return True
        except (json.JSONDecodeError, KeyError):
            return False
    
    def generar_reporte(self) -> str:
        """Genera un reporte detallado del estado actual."""
        reporte = []
        reporte.append("=" * 50)
        reporte.append("       REPORTE DE CONTROL DE POPEYOS")
        reporte.append("=" * 50)
        reporte.append(f"Fecha del reporte: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        reporte.append("")
        reporte.append("DATOS DE INVENTARIO:")
        reporte.append(f"   Cantidad inicial: {self.cantidad_inicial}")
        reporte.append(f"   Cantidad actual:  {self.cantidad_actual}")
        reporte.append(f"   Popeyos vendidos: {self.cantidad_vendida}")
        reporte.append(f"   Consumo propio:   {self.consumo_propio}")
        reporte.append("")
        reporte.append("DATOS FINANCIEROS:")
        reporte.append(f"   Precio de costo:    Bs. {self.precio_costo:.2f}")
        reporte.append(f"   Precio de venta:    Bs. {self.precio_venta:.2f}")
        reporte.append(f"   Ganancia por unidad: Bs. {self.precio_venta - self.precio_costo:.2f}")
        reporte.append("")
        reporte.append(f"   Total invertido:    Bs. {self.costo_total_invertido:.2f}")
        reporte.append(f"   Total ventas:       Bs. {self.total_ventas:.2f}")
        reporte.append(f"   Ganancia total:     Bs. {self.ganancia_total:.2f}")
        reporte.append(f"   Ganancia esperada:  Bs. {self.ganancia_esperada:.2f}")
        reporte.append("")
        reporte.append("VALIDACION:")
        reporte.append(f"   Estado de ganancias: {self.estado_ganancias}")
        reporte.append(f"   Cantidad esperada:   {self.cantidad_esperada}")
        
        if self.hay_fuga:
            reporte.append("")
            reporte.append("ALERTA DE FUGA!")
            reporte.append(f"   Popeyos faltantes: {self.popeyos_faltantes}")
        else:
            reporte.append("   Estado de inventario: SIN FUGAS")
        
        reporte.append("")
        reporte.append("=" * 50)
        
        if self.ventas:
            reporte.append("HISTORIAL DE VENTAS:")
            reporte.append("-" * 50)
            for venta in self.ventas:
                reporte.append(f"   #{venta.id} | {venta.fecha} | Bs. {venta.precio_venta:.2f} | Gan: Bs. {venta.ganancia:.2f}")
        
        return "\n".join(reporte)
