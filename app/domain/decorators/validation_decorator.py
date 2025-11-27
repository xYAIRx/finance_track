# Decorador concreto para validación
from app.domain.decorators.transaction_decorator import TransactionServiceDecorator
from app.domain.models.transaccion import Transaccion
from app.domain.exceptions import ValidationException


class ValidationDecorator(TransactionServiceDecorator):
    """
    Decorador que agrega validación a las operaciones
    Verifica que los datos sean válidos antes de ejecutar
    """
    
    def registrar_ingreso(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Valida y registra ingreso"""
        self._validate_transaction(cuenta_id, monto)
        return self._service.registrar_ingreso(cuenta_id, monto, categoria_id, descripcion)
    
    def registrar_gasto(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Valida y registra gasto"""
        self._validate_transaction(cuenta_id, monto)
        return self._service.registrar_gasto(cuenta_id, monto, categoria_id, descripcion)
    
    def registrar_transferencia(self, cuenta_origen_id: int, cuenta_destino_id: int, monto: float, descripcion: str = None) -> tuple:
        """Valida y registra transferencia"""
        self._validate_transaction(cuenta_origen_id, monto)
        if cuenta_origen_id == cuenta_destino_id:
            raise ValidationException("No se puede transferir a la misma cuenta")
        return self._service.registrar_transferencia(cuenta_origen_id, cuenta_destino_id, monto, descripcion)
    
    def _validate_transaction(self, cuenta_id: int, monto: float):
        """Validaciones comunes"""
        if cuenta_id is None or cuenta_id <= 0:
            raise ValidationException("ID de cuenta inválido")
        if monto is None or monto <= 0:
            raise ValidationException("El monto debe ser mayor a cero")
        if monto > 1000000:
            raise ValidationException("El monto excede el límite permitido")
