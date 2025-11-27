# Decorador para validación de exportaciones
from app.domain.decorators.export_decorator import ExportServiceDecorator
from app.domain.exceptions import ValidationException
from typing import Any, List, Dict


class ValidationExportDecorator(ExportServiceDecorator):
    """
    Decorador que agrega validación a las exportaciones
    Verifica que los datos sean válidos antes de exportar
    """
    
    def export_transactions(self, transacciones: List[Any], filename: str = None) -> str:
        """Exporta transacciones con validación"""
        self._validate_transactions(transacciones)
        return self._service.export_transactions(transacciones, filename)
    
    def export_monthly_report(self, reporte: Dict[str, Any], filename: str = None) -> str:
        """Exporta reporte mensual con validación"""
        self._validate_monthly_report(reporte)
        return self._service.export_monthly_report(reporte, filename)
    
    def export_category_report(self, categorias: List[Dict], filename: str = None) -> str:
        """Exporta reporte por categorías con validación"""
        self._validate_categories(categorias)
        return self._service.export_category_report(categorias, filename)
    
    def export_accounts_report(self, cuentas: List[Any], filename: str = None) -> str:
        """Exporta reporte de cuentas con validación"""
        self._validate_accounts(cuentas)
        return self._service.export_accounts_report(cuentas, filename)
    
    def _validate_transactions(self, transacciones: List[Any]):
        """Valida lista de transacciones"""
        if not transacciones:
            raise ValidationException("No hay transacciones para exportar")
        if len(transacciones) > 10000:
            raise ValidationException("Demasiadas transacciones para exportar (máximo 10,000)")
    
    def _validate_monthly_report(self, reporte: Dict[str, Any]):
        """Valida reporte mensual"""
        if not reporte:
            raise ValidationException("Reporte vacío")
        required_fields = ['mes', 'anio', 'total_ingresos', 'total_gastos']
        for field in required_fields:
            if field not in reporte:
                raise ValidationException(f"Campo requerido faltante: {field}")
    
    def _validate_categories(self, categorias: List[Dict]):
        """Valida lista de categorías"""
        if not categorias:
            raise ValidationException("No hay categorías para exportar")
    
    def _validate_accounts(self, cuentas: List[Any]):
        """Valida lista de cuentas"""
        if not cuentas:
            raise ValidationException("No hay cuentas para exportar")
