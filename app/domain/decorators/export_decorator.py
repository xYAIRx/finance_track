# Decorator Pattern para servicios de exportación
# Permite agregar funcionalidad a exportadores de manera dinámica
from abc import ABC, abstractmethod
from typing import Any, List, Dict


class ExportService(ABC):
    """
    Interfaz base para servicios de exportación (Decorator Pattern)
    """
    
    @abstractmethod
    def export_transactions(self, transacciones: List[Any], filename: str = None) -> str:
        """Exporta transacciones"""
        pass
    
    @abstractmethod
    def export_monthly_report(self, reporte: Dict[str, Any], filename: str = None) -> str:
        """Exporta reporte mensual"""
        pass
    
    @abstractmethod
    def export_category_report(self, categorias: List[Dict], filename: str = None) -> str:
        """Exporta reporte por categorías"""
        pass
    
    @abstractmethod
    def export_accounts_report(self, cuentas: List[Any], filename: str = None) -> str:
        """Exporta reporte de cuentas"""
        pass


class ExportServiceDecorator(ExportService):
    """
    Decorador base para servicios de exportación
    Implementa el patrón Decorator (GoF)
    """
    
    def __init__(self, service: ExportService):
        """
        Args:
            service: El servicio a decorar
        """
        self._service = service
    
    def export_transactions(self, transacciones: List[Any], filename: str = None) -> str:
        return self._service.export_transactions(transacciones, filename)
    
    def export_monthly_report(self, reporte: Dict[str, Any], filename: str = None) -> str:
        return self._service.export_monthly_report(reporte, filename)
    
    def export_category_report(self, categorias: List[Dict], filename: str = None) -> str:
        return self._service.export_category_report(categorias, filename)
    
    def export_accounts_report(self, cuentas: List[Any], filename: str = None) -> str:
        return self._service.export_accounts_report(cuentas, filename)
