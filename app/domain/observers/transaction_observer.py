# Observer Pattern - Base (GoF)
# Permite notificar a múltiples objetos sobre cambios en transacciones
from abc import ABC, abstractmethod
from app.domain.models.transaccion import Transaccion


class TransactionObserver(ABC):
    """
    Observer Pattern (GoF) - Interfaz base
    Define el contrato para observadores de transacciones
    """
    
    @abstractmethod
    def update(self, transaction: Transaccion) -> None:
        """
        Método llamado cuando ocurre una transacción
        Args:
            transaction: La transacción que fue registrada
        """
        pass


class TransactionSubject:
    """
    Subject en el patrón Observer
    Mantiene lista de observadores y los notifica de cambios
    """
    
    def __init__(self):
        self._observers: list[TransactionObserver] = []
    
    def attach(self, observer: TransactionObserver) -> None:
        """Agrega un observador"""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer: TransactionObserver) -> None:
        """Remueve un observador"""
        if observer in self._observers:
            self._observers.remove(observer)
    
    def notify(self, transaction: Transaccion) -> None:
        """Notifica a todos los observadores"""
        for observer in self._observers:
            observer.update(transaction)
