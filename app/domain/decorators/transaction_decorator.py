# Decorator Pattern - Base (GoF)
# Permite agregar funcionalidad a servicios de forma dinámica
from abc import ABC, abstractmethod
from app.domain.models.transaccion import Transaccion


class TransactionServiceDecorator(ABC):
    """
    Decorator Pattern (GoF) - Clase base
    Envuelve un servicio de transacciones para agregar funcionalidad
    """
    
    def __init__(self, service):
        """
        Args:
            service: El servicio a decorar (puede ser otro decorador)
        """
        self._service = service
    
    @abstractmethod
    def registrar_ingreso(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        pass
    
    @abstractmethod
    def registrar_gasto(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        pass
    
    @abstractmethod
    def registrar_transferencia(self, cuenta_origen_id: int, cuenta_destino_id: int, monto: float, descripcion: str = None) -> tuple:
        pass
