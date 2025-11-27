# Servicio para exportar datos a Excel (implementa interfaz ExportService)
# Usa openpyxl para generar archivos Excel con formato profesional
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime
from typing import List, Dict, Any
import os
from app.domain.decorators.export_decorator import ExportService


class ExcelExportService(ExportService):
    """
    Servicio para exportar reportes financieros a Excel
    Genera archivos .xlsx con formato profesional
    """
    
    def __init__(self, output_dir: str = 'exports'):
        """
        Args:
            output_dir: Directorio donde se guardarán los archivos Excel
        """
        # Usar ruta absoluta
        if not os.path.isabs(output_dir):
            # Crear en el directorio del proyecto
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.output_dir = os.path.join(base_dir, output_dir)
        else:
            self.output_dir = output_dir
            
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def export_transactions(self, transacciones: List[Any], filename: str = None) -> str:
        """
        Exporta lista de transacciones a Excel
        Args:
            transacciones: Lista de objetos Transaccion
            filename: Nombre del archivo (opcional)
        Returns:
            Ruta del archivo generado
        """
        if filename is None:
            filename = f"transacciones_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        filepath = os.path.join(self.output_dir, filename)
        
        # Crear workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Transacciones"
        
        # Estilos
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=12)
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # Encabezados
        headers = ['ID', 'Fecha', 'Tipo', 'Monto', 'Descripción', 'Cuenta ID', 'Categoría ID']
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = border
        
        # Datos
        for row, trans in enumerate(transacciones, 2):
            ws.cell(row=row, column=1, value=trans.id).border = border
            ws.cell(row=row, column=2, value=trans.fecha.strftime('%Y-%m-%d %H:%M')).border = border
            ws.cell(row=row, column=3, value=trans.tipo).border = border
            
            # Monto con formato
            monto_cell = ws.cell(row=row, column=4, value=trans.monto)
            monto_cell.number_format = '$#,##0.00'
            monto_cell.border = border
            
            ws.cell(row=row, column=5, value=trans.descripcion or '').border = border
            ws.cell(row=row, column=6, value=trans.cuenta_id).border = border
            ws.cell(row=row, column=7, value=trans.categoria_id or '').border = border
        
        # Ajustar ancho de columnas
        for col in range(1, len(headers) + 1):
            ws.column_dimensions[get_column_letter(col)].width = 15
        
        # Guardar
        wb.save(filepath)
        return filepath
    
    def export_monthly_report(self, reporte: Dict[str, Any], filename: str = None) -> str:
        """
        Exporta reporte mensual a Excel
        Args:
            reporte: Diccionario con datos del reporte mensual
            filename: Nombre del archivo (opcional)
        Returns:
            Ruta del archivo generado
        """
        if filename is None:
            filename = f"reporte_mensual_{reporte.get('mes', '')}_{reporte.get('anio', '')}.xlsx"
        
        filepath = os.path.join(self.output_dir, filename)
        
        wb = Workbook()
        ws = wb.active
        ws.title = f"Reporte {reporte.get('mes')}-{reporte.get('anio')}"
        
        # Título
        ws.merge_cells('A1:D1')
        title_cell = ws['A1']
        title_cell.value = f"Reporte Mensual - {reporte.get('mes')}/{reporte.get('anio')}"
        title_cell.font = Font(bold=True, size=16, color="1F4E78")
        title_cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Fecha de generación
        ws.merge_cells('A2:D2')
        ws['A2'] = f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        ws['A2'].alignment = Alignment(horizontal='center')
        
        # Resumen
        row = 4
        summary_data = [
            ('Total Ingresos', reporte.get('total_ingresos', 0)),
            ('Total Gastos', reporte.get('total_gastos', 0)),
            ('Balance', reporte.get('balance', 0)),
            ('Ahorro', reporte.get('ahorro', 0))
        ]
        
        for label, value in summary_data:
            ws.cell(row=row, column=1, value=label).font = Font(bold=True)
            value_cell = ws.cell(row=row, column=2, value=value)
            value_cell.number_format = '$#,##0.00'
            
            # Color según valor
            if label == 'Balance' or label == 'Ahorro':
                if value >= 0:
                    value_cell.font = Font(color="00B050")  # Verde
                else:
                    value_cell.font = Font(color="FF0000")  # Rojo
            
            row += 1
        
        # Ajustar columnas
        ws.column_dimensions['A'].width = 20
        ws.column_dimensions['B'].width = 15
        
        wb.save(filepath)
        return filepath
    
    def export_category_report(self, categorias: List[Dict], filename: str = None) -> str:
        """
        Exporta reporte por categorías a Excel
        Args:
            categorias: Lista de diccionarios con datos por categoría
            filename: Nombre del archivo (opcional)
        Returns:
            Ruta del archivo generado
        """
        if filename is None:
            filename = f"reporte_categorias_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        filepath = os.path.join(self.output_dir, filename)
        
        wb = Workbook()
        ws = wb.active
        ws.title = "Gastos por Categoría"
        
        # Título
        ws.merge_cells('A1:D1')
        title_cell = ws['A1']
        title_cell.value = "Reporte de Gastos por Categoría"
        title_cell.font = Font(bold=True, size=16, color="1F4E78")
        title_cell.alignment = Alignment(horizontal='center')
        
        # Encabezados
        headers = ['Categoría', 'Total Gastado', 'Transacciones', 'Porcentaje']
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=3, column=col, value=header)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center')
        
        # Calcular total
        total_general = sum(cat.get('total', 0) for cat in categorias)
        
        # Datos
        for row, cat in enumerate(categorias, 4):
            ws.cell(row=row, column=1, value=cat.get('categoria_nombre', ''))
            
            total_cell = ws.cell(row=row, column=2, value=cat.get('total', 0))
            total_cell.number_format = '$#,##0.00'
            
            ws.cell(row=row, column=3, value=cat.get('num_transacciones', 0))
            
            # Porcentaje
            porcentaje = (cat.get('total', 0) / total_general * 100) if total_general > 0 else 0
            porcentaje_cell = ws.cell(row=row, column=4, value=porcentaje / 100)
            porcentaje_cell.number_format = '0.00%'
        
        # Total
        total_row = len(categorias) + 4
        ws.cell(row=total_row, column=1, value='TOTAL').font = Font(bold=True)
        total_cell = ws.cell(row=total_row, column=2, value=total_general)
        total_cell.number_format = '$#,##0.00'
        total_cell.font = Font(bold=True)
        
        # Ajustar columnas
        for col in range(1, 5):
            ws.column_dimensions[get_column_letter(col)].width = 18
        
        wb.save(filepath)
        return filepath
    
    def export_accounts_report(self, cuentas: List[Any], filename: str = None) -> str:
        """
        Exporta reporte de cuentas a Excel
        Args:
            cuentas: Lista de objetos Cuenta
            filename: Nombre del archivo (opcional)
        Returns:
            Ruta del archivo generado
        """
        if filename is None:
            filename = f"reporte_cuentas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        filepath = os.path.join(self.output_dir, filename)
        
        wb = Workbook()
        ws = wb.active
        ws.title = "Cuentas"
        
        # Título
        ws.merge_cells('A1:E1')
        title_cell = ws['A1']
        title_cell.value = "Reporte de Cuentas"
        title_cell.font = Font(bold=True, size=16, color="1F4E78")
        title_cell.alignment = Alignment(horizontal='center')
        
        # Encabezados
        headers = ['ID', 'Nombre', 'Tipo', 'Saldo', 'Moneda']
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=3, column=col, value=header)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center')
        
        # Datos
        total_patrimonio = 0
        for row, cuenta in enumerate(cuentas, 4):
            ws.cell(row=row, column=1, value=cuenta.id)
            ws.cell(row=row, column=2, value=cuenta.nombre)
            ws.cell(row=row, column=3, value=cuenta.tipo)
            
            saldo_cell = ws.cell(row=row, column=4, value=cuenta.saldo)
            saldo_cell.number_format = '$#,##0.00'
            
            ws.cell(row=row, column=5, value=cuenta.moneda)
            
            total_patrimonio += cuenta.saldo
        
        # Total
        total_row = len(cuentas) + 4
        ws.merge_cells(f'A{total_row}:C{total_row}')
        ws.cell(row=total_row, column=1, value='PATRIMONIO TOTAL').font = Font(bold=True, size=12)
        total_cell = ws.cell(row=total_row, column=4, value=total_patrimonio)
        total_cell.number_format = '$#,##0.00'
        total_cell.font = Font(bold=True, size=12, color="00B050")
        
        # Ajustar columnas
        ws.column_dimensions['A'].width = 8
        ws.column_dimensions['B'].width = 25
        ws.column_dimensions['C'].width = 15
        ws.column_dimensions['D'].width = 15
        ws.column_dimensions['E'].width = 10
        
        wb.save(filepath)
        return filepath
