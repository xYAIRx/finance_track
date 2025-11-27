# Exportación a Excel - Documentación

## 📊 Funcionalidad de Exportación a Excel

Se ha implementado un sistema completo de exportación a Excel para todos los reportes financieros de la aplicación.

## ✨ Características

### Formatos Profesionales
- **Encabezados con color**: Azul corporativo con texto blanco
- **Formato de moneda**: `$#,##0.00` para todos los montos
- **Formato de porcentajes**: `0.00%` para porcentajes
- **Colores condicionales**: Verde para positivos, rojo para negativos
- **Bordes y alineación**: Tablas bien estructuradas
- **Anchos automáticos**: Columnas ajustadas al contenido

### Reportes Disponibles

#### 1. Exportar Transacciones
**Ruta**: `/export/transacciones`
**Botón**: En página de Transacciones
**Contenido**:
- ID, Fecha, Tipo, Monto, Descripción
- Cuenta ID, Categoría ID
- Formato de moneda automático
- Ordenado por fecha descendente

#### 2. Exportar Reporte Mensual
**Ruta**: `/export/reporte-mensual`
**Botón**: En página de Reportes
**Contenido**:
- Total Ingresos (verde)
- Total Gastos (rojo)
- Balance (verde/rojo según signo)
- Ahorro
- Fecha de generación

#### 3. Exportar Reporte por Categorías
**Ruta**: `/export/reporte-categorias`
**Botón**: En página de Reportes
**Contenido**:
- Categoría, Total Gastado
- Número de Transacciones
- Porcentaje del total
- Total general

#### 4. Exportar Reporte de Cuentas
**Ruta**: `/export/reporte-cuentas`
**Botón**: En página de Cuentas
**Contenido**:
- ID, Nombre, Tipo
- Saldo, Moneda
- Patrimonio Total (destacado)

## 🛠️ Implementación Técnica

### Servicio de Exportación
**Archivo**: `app/domain/services/excel_export_service.py`

```python
class ExcelExportService:
    def __init__(self, output_dir='exports'):
        # Crea directorio si no existe
        
    def export_transactions(self, transacciones, filename=None):
        # Exporta transacciones con formato
        
    def export_monthly_report(self, reporte, filename=None):
        # Exporta reporte mensual
        
    def export_category_report(self, categorias, filename=None):
        # Exporta reporte por categorías
        
    def export_accounts_report(self, cuentas, filename=None):
        # Exporta reporte de cuentas
```

### Controlador de Exportación
**Archivo**: `app/web/controllers/export_controller.py`

Rutas implementadas:
- `GET /export/transacciones`
- `GET /export/reporte-mensual`
- `GET /export/reporte-categorias`
- `GET /export/reporte-cuentas`

Todas las rutas están protegidas con `@login_required`.

### Dependencia Agregada
**openpyxl==3.1.2** en `requirements.txt`

## 📁 Estructura de Archivos Excel

### Ejemplo: Reporte Mensual
```
┌─────────────────────────────────────┐
│  Reporte Mensual - 11/2025          │ (Título centrado)
│  Generado: 2025-11-26 11:24:00     │
├─────────────────────────────────────┤
│ Total Ingresos    │  $5,000.00     │
│ Total Gastos      │  $3,500.00     │
│ Balance           │  $1,500.00 ✓   │ (Verde)
│ Ahorro            │  $1,500.00 ✓   │ (Verde)
└─────────────────────────────────────┘
```

### Ejemplo: Reporte por Categorías
```
┌──────────────────────────────────────────────┐
│     Reporte de Gastos por Categoría          │
├──────────────┬─────────────┬──────┬──────────┤
│ Categoría    │ Total       │ Trans│ %        │
├──────────────┼─────────────┼──────┼──────────┤
│ Alimentación │ $1,200.00   │  15  │ 34.29%   │
│ Transporte   │ $800.00     │  8   │ 22.86%   │
│ Servicios    │ $500.00     │  3   │ 14.29%   │
├──────────────┼─────────────┼──────┼──────────┤
│ TOTAL        │ $3,500.00   │      │          │
└──────────────┴─────────────┴──────┴──────────┘
```

## 🎨 Estilos Aplicados

### Colores
- **Encabezados**: `#4472C4` (Azul corporativo)
- **Texto encabezado**: Blanco
- **Positivos**: `#00B050` (Verde)
- **Negativos**: `#FF0000` (Rojo)

### Fuentes
- **Encabezados**: Bold, 12pt
- **Título**: Bold, 16pt
- **Totales**: Bold, 12pt

## 🚀 Uso

### Desde la Interfaz Web
1. Navegar a la sección deseada (Transacciones, Reportes, Cuentas)
2. Hacer clic en el botón "📊 Exportar a Excel"
3. El archivo se descarga automáticamente

### Desde Código
```python
from app.domain.services.excel_export_service import ExcelExportService

excel_service = ExcelExportService()

# Exportar transacciones
filepath = excel_service.export_transactions(transacciones)

# Exportar reporte mensual
filepath = excel_service.export_monthly_report(reporte_data)
```

## 📂 Ubicación de Archivos

Los archivos Excel se guardan en:
```
finance_track/
└── exports/
    ├── transacciones_20251126_112400.xlsx
    ├── reporte_mensual_11_2025.xlsx
    ├── reporte_categorias_20251126_112400.xlsx
    └── reporte_cuentas_20251126_112400.xlsx
```

## ✅ Ventajas

1. **Formato Profesional**: Archivos listos para presentaciones
2. **Fácil Análisis**: Compatible con Excel, Google Sheets, LibreOffice
3. **Datos Completos**: Toda la información relevante incluida
4. **Automático**: Un clic para exportar
5. **Personalizable**: Fácil agregar nuevos formatos

## 🔧 Instalación

```bash
pip install openpyxl==3.1.2
```

---

**Estado**: ✅ Funcionalidad completa implementada
**Archivos creados**: 2 (ExcelExportService, ExportController)
**Rutas agregadas**: 4 endpoints de exportación
**Botones en UI**: 5 botones de exportación
