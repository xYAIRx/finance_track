# Observer concreto para notificaciones
from app.domain.observers.transaction_observer import TransactionObserver
from app.domain.models.transaccion import Transaccion
from datetime import datetime


class NotificationObserver(TransactionObserver):
    """
    Observer concreto que registra notificaciones
    Se activa cuando se registra cualquier transacción
    """
    
    def __init__(self):
        self.notifications = []
    
    def update(self, transaction: Transaccion) -> None:
        """
        Registra una notificación de la transacción
        """
        notification = {
            'tipo': transaction.tipo,
            'monto': transaction.monto,
            'descripcion': transaction.descripcion,
            'fecha': datetime.now(),
            'transaccion_id': transaction.id
        }
        
        self.notifications.append(notification)
        
        # Mensaje de log
        mensaje = f"[NotificationObserver] {transaction.tipo}: ${transaction.monto:.2f}"
        if transaction.descripcion:
            mensaje += f" - {transaction.descripcion}"
        print(mensaje)
    
    def get_recent_notifications(self, limit: int = 10) -> list:
        """Obtiene las notificaciones más recientes"""
        return self.notifications[-limit:]
