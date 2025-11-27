# Command Pattern - Base (GoF)
# Encapsula operaciones como objetos, permitiendo undo/redo
from abc import ABC, abstractmethod
from app.domain.models.transaccion import Transaccion
from typing import Optional


class TransactionCommand(ABC):
    """
    Command Pattern (GoF) - Interfaz base
    Encapsula una operación de transacción como objeto
    Permite ejecutar, deshacer y rehacer operaciones
    """
    
    @abstractmethod
    def execute(self) -> Transaccion:
        """
        Ejecuta el comando
        Returns:
            La transacción creada
        """
        pass
    
    @abstractmethod
    def undo(self) -> bool:
        """
        Deshace el comando
        Returns:
            True si se deshizo correctamente
        """
        pass
    
    def get_description(self) -> str:
        """Descripción del comando para logging"""
        return self.__class__.__name__
