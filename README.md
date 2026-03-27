# 🍗 Sistema de Control de Popeyos

Sistema de gestión de inventario y ventas para un negocio de popeyos (comida).

## 📋 Características

- **Gestión de Inventario**: Control de stock de popeyos
- **Registro de Ventas**: Seguimiento de ventas diarias
- **Cálculo de Ganancias**: Fórmulas automáticas de profit
- **Sistema de Fiados**: Manejo de ventas fiadas
- **Recomendaciones IA**: Sugerencias de precios basadas en costos
- **Reportes**: Historial completo de ventas
- **Detección de Fugas**: Alertas cuando hay inconsistencias en el inventario

## 🚀 Cómo Ejecutar

### Requisitos
- Python 3.7 o superior
- tkinter (incluido con Python)

### Ejecución
1. Asegúrate de tener Python instalado
2. Ejecuta el archivo `ejecutar.bat`

O desde terminal:
```bash
python interfaz.py
```

## 📁 Estructura del Proyecto

```
control-popeyo/
├── interfaz.py       # Ventana principal y UI
├── modelo.py         # Lógica de negocio y datos
├── datos_popeyos.json  # Archivo de datos (JSON)
├── ejecutar.bat      # Script para ejecutar el programa
└── README.md         # Este archivo
```

## 🖥️ Screenshots

El sistema cuenta con:
- Panel de estadísticas en tiempo real
- Botones para vender, fiados e historial
- Ventanas emergentes para vender y gestionar fiados
- Alertas de fugas de inventario

## 💰 Fórmula de Ganancias

```
Ganancia Total = (Cantidad Vendida × Precio Venta) - Costo Total
```

## 📊 Funcionalidades

### Ventas
- Vender popeyos individuales o en cantidad
- Ver preview de venta antes de confirmar
- Alertas de stock bajo

### Fiados
- Registrar ventas fiadas
- Añadir más popeyos a fiados existentes
- Marcar fiados como pagados
- Ver quién debe y cuánto

### Historial
- Registro completo de todas las ventas
- Separación entre ventas normales y fiados pagados
- Estadísticas detalladas

## 🔧 Tecnologías

- **Lenguaje**: Python 3
- **GUI**: tkinter
- **Almacenamiento**: JSON
- **IDE**: VS Code

## 👨‍💻 Autor

Sistema creado para gestión de negocio de popeyos

## 📝 Licencia

Este proyecto es de uso libre para quien lo necesite.
