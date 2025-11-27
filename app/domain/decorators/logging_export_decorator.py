# Decorador para logging de exportaciones
from app.domain.decorators.export_decorator import ExportServiceDecorator
from datetime import datetime
from typing import Any, List, Dict


class LoggingExportDecorator(ExportServiceDecorator):
    """
    Decorador que agrega logging a las exportaciones
    Registra todas las operaciones de exportación
    """
    
    def __init__(self, service):
        super().__init__(service)
        self.export_logs = []
    
    def export_transactions(self, transacciones: List[Any], filename: str = None) -> str:
        """Exporta transacciones con logging"""
        self._log(f"Iniciando exportación de {len(transacciones)} transacciones")
        try:
            filepath = self._service.export_transactions(transacciones, filename)
            self._log(f"Exportación exitosa: {filepath}")
            return filepath
        except Exception as e:
            self._log(f"Error en exportación: {str(e)}", level="ERROR")
            raise
    
    def export_monthly_report(self, reporte: Dict[str, Any], filename: str = None) -> str:
        """Exporta reporte mensual con logging"""
        self._log(f"Iniciando exportación de reporte mensual {reporte.get('mes')}/{reporte.get('anio')}")
        try:
            filepath = self._service.export_monthly_report(reporte, filename)
            self._log(f"Exportación exitosa: {filepath}")
            return filepath
        except Exception as e:
            self._log(f"Error en exportación: {str(e)}", level="ERROR")
            raise
    
    def export_category_report(self, categorias: List[Dict], filename: str = None) -> str:
        """Exporta reporte por categorías con logging"""
        self._log(f"Iniciando exportación de {len(categorias)} categorías")
        try:
            filepath = self._service.export_category_report(categorias, filename)
            self._log(f"Exportación exitosa: {filepath}")
            return filepath
        except Exception as e:
            self._log(f"Error en exportación: {str(e)}", level="ERROR")
            raise
    
    def export_accounts_report(self, cuentas: List[Any], filename: str = None) -> str:
        """Exporta reporte de cuentas con logging"""
        self._log(f"Iniciando exportación de {len(cuentas)} cuentas")
        try:
            filepath = self._service.export_accounts_report(cuentas, filename)
            self._log(f"Exportación exitosa: {filepath}")
            return filepath
        except Exception as e:
            self._log(f"Error en exportación: {str(e)}", level="ERROR")
            raise
    
    def _log(self, message: str, level: str = "INFO"):
        """Registra un mensaje en el log"""
        log_entry = {
            'timestamp': datetime.now(),
            'level': level,
            'message': message
        }
        self.export_logs.append(log_entry)
        print(f"[EXPORT {level} {log_entry['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}] {message}")
    
    def get_logs(self):
        """Obtiene todos los logs de exportación"""
        return self.export_logs
