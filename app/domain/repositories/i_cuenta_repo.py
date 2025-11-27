# Interfaz del repositorio de Cuenta (ISP, DIP, LSP)
from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.cuenta import Cuenta


class ICuentaRepository(ABC):
    """Interfaz del repositorio de Cuenta (ISP, DIP)"""
    
    @abstractmethod
    def crear(self, cuenta: Cuenta) -> Cuenta:
        """Crea una nueva cuenta"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, cuenta_id: int) -> Optional[Cuenta]:
        """Obtiene una cuenta por su ID"""
        pass
    
    @abstractmethod
    def obtener_por_usuario(self, usuario_id: int) -> List[Cuenta]:
        """Obtiene todas las cuentas de un usuario"""
        pass
    
    @abstractmethod
    def actualizar(self, cuenta: Cuenta) -> Cuenta:
        """Actualiza una cuenta existente"""
        pass
    
    @abstractmethod
    def eliminar(self, cuenta_id: int) -> bool:
        """Elimina una cuenta"""
        pass
    
    @abstractmethod
    def actualizar_saldo(self, cuenta_id: int, monto: float) -> bool:
        """Actualiza el saldo de una cuenta"""
        pass
