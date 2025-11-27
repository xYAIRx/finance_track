# Interfaz del repositorio de Transacción (ISP, DIP, LSP)
from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import date
from app.domain.models.transaccion import Transaccion


class ITransaccionRepository(ABC):
    """Interfaz del repositorio de Transacción (ISP, DIP)"""
    
    @abstractmethod
    def crear(self, transaccion: Transaccion) -> Transaccion:
        """Crea una nueva transacción"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, transaccion_id: int) -> Optional[Transaccion]:
        """Obtiene una transacción por su ID"""
        pass
    
    @abstractmethod
    def obtener_por_cuenta(self, cuenta_id: int, limite: int = 100) -> List[Transaccion]:
        """Obtiene transacciones de una cuenta"""
        pass
    
    @abstractmethod
    def obtener_por_categoria(self, categoria_id: int, fecha_inicio: date = None, fecha_fin: date = None) -> List[Transaccion]:
        """Obtiene transacciones de una categoría en un rango de fechas"""
        pass
    
    @abstractmethod
    def obtener_por_rango_fechas(self, cuenta_id: int, fecha_inicio: date, fecha_fin: date) -> List[Transaccion]:
        """Obtiene transacciones en un rango de fechas"""
        pass
    
    @abstractmethod
    def actualizar(self, transaccion: Transaccion) -> Transaccion:
        """Actualiza una transacción existente"""
        pass
    
    @abstractmethod
    def eliminar(self, transaccion_id: int) -> bool:
        """Elimina una transacción"""
        pass
