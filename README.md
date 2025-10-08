# Portfolio Rebalancing System

Un sistema simple para gestionar y rebalancear portafolios de acciones, calculando las operaciones necesarias para mantener la asignación objetivo de activos.

## 📋 Descripción

Este proyecto implementa un sistema de gestión de portafolios que permite:

- **Crear acciones** con seguimiento de precios históricos
- **Definir asignaciones objetivo** para cada acción en el portafolio
- **Calcular operaciones de rebalanceo** automáticamente
- **Generar reportes legibles** de las operaciones necesarias

El sistema calcula la diferencia entre la asignación actual y la asignación objetivo, determinando qué acciones comprar o vender para mantener el balance deseado.

## Flujo de Trabajo

1. Crear acciones con precios iniciales
2. Definir asignación objetivo del portafolio
3. Ejecutar análisis de rebalanceo
4. Generar reporte de operaciones necesarias

## 📁 Estructura del Proyecto

```
portfolio/
├── stock.py          # Clase Stock para acciones individuales
├── portfolio.py      # Clase Portfolio para gestión de portafolios
├── operations.py     # Clase Operation para operaciones de trading
├── main.py          # Script principal con ejemplo de uso
└── README.md        # Este archivo
```

## 🔧 Instalación y Ejecución

### Requisitos

- Python 3.8+
- No se requieren dependencias externas

### Ejecución

```bash
# Clonar o descargar el proyecto
cd portfolio

# Ejecutar el ejemplo
python main.py
```

## 📊 Suposiciones

Al leer el enunciado me surgieron varias preguntas: ¿Cómo se comportan los stocks?¿Como el _ownership_ de un stock es decimal, calcular lo que se debe vender es solo la diferencia no?¿Es realmente sólo eso el problema?¿Se deben aplicar las operaciones que se calculan?¿Se deben guardar, imprimir o retornar? Etc.

Con todo esto en mente, fue (muy) necesario hacer los siguientes supuestos:

- No hay limitaciones para comprar y vender stocks, se tiene oferta y demanda infinita.
- La operación de balanceo se realiza respecto a un nuevo set _allocated_, por lo que presenta un cambio en el sistema.
- El portafolio comienza vacío.
