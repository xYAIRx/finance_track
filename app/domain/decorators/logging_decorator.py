# Decorador concreto para logging
from app.domain.decorators.transaction_decorator import TransactionServiceDecorator
from app.domain.models.transaccion import Transaccion
from datetime import datetime


class LoggingDecorator(TransactionServiceDecorator):
    """
    Decorador que agrega logging a las operaciones
    Registra todas las operaciones en un log
    """
    
    def __init__(self, service):
        super().__init__(service)
        self.logs = []
    
    def registrar_ingreso(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Registra ingreso con logging"""
        self._log(f"INGRESO: Cuenta {cuenta_id}, Monto ${monto:.2f}")
        try:
            result = self._service.registrar_ingreso(cuenta_id, monto, categoria_id, descripcion)
            self._log(f"INGRESO EXITOSO: ID {result.id}")
            return result
        except Exception as e:
            self._log(f"ERROR EN INGRESO: {str(e)}")
            raise
    
    def registrar_gasto(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Registra gasto con logging"""
        self._log(f"GASTO: Cuenta {cuenta_id}, Monto ${monto:.2f}")
        try:
            result = self._service.registrar_gasto(cuenta_id, monto, categoria_id, descripcion)
            self._log(f"GASTO EXITOSO: ID {result.id}")
            return result
        except Exception as e:
            self._log(f"ERROR EN GASTO: {str(e)}")
            raise
    
    def registrar_transferencia(self, cuenta_origen_id: int, cuenta_destino_id: int, monto: float, descripcion: str = None) -> tuple:
        """Registra transferencia con logging"""
        self._log(f"TRANSFERENCIA: De {cuenta_origen_id} a {cuenta_destino_id}, Monto ${monto:.2f}")
        try:
            result = self._service.registrar_transferencia(cuenta_origen_id, cuenta_destino_id, monto, descripcion)
            self._log(f"TRANSFERENCIA EXITOSA")
            return result
        except Exception as e:
            self._log(f"ERROR EN TRANSFERENCIA: {str(e)}")
            raise
    
    def _log(self, message: str):
        """Registra un mensaje en el log"""
        log_entry = {
            'timestamp': datetime.now(),
            'message': message
        }
        self.logs.append(log_entry)
        print(f"[LOG {log_entry['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}] {message}")
    
    def get_logs(self):
        """Obtiene todos los logs"""
        return self.logs
