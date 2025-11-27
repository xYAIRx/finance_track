# Decorador concreto para auditoría
from app.domain.decorators.transaction_decorator import TransactionServiceDecorator
from app.domain.models.transaccion import Transaccion
from datetime import datetime


class AuditDecorator(TransactionServiceDecorator):
    """
    Decorador que agrega auditoría a las operaciones
    Mantiene un registro detallado de todas las operaciones para compliance
    """
    
    def __init__(self, service):
        super().__init__(service)
        self.audit_trail = []
    
    def registrar_ingreso(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Registra ingreso con auditoría"""
        audit_entry = self._create_audit_entry('INGRESO', cuenta_id, monto, categoria_id, descripcion)
        try:
            result = self._service.registrar_ingreso(cuenta_id, monto, categoria_id, descripcion)
            audit_entry['status'] = 'SUCCESS'
            audit_entry['transaction_id'] = result.id
            return result
        except Exception as e:
            audit_entry['status'] = 'FAILED'
            audit_entry['error'] = str(e)
            raise
        finally:
            self.audit_trail.append(audit_entry)
    
    def registrar_gasto(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Registra gasto con auditoría"""
        audit_entry = self._create_audit_entry('GASTO', cuenta_id, monto, categoria_id, descripcion)
        try:
            result = self._service.registrar_gasto(cuenta_id, monto, categoria_id, descripcion)
            audit_entry['status'] = 'SUCCESS'
            audit_entry['transaction_id'] = result.id
            return result
        except Exception as e:
            audit_entry['status'] = 'FAILED'
            audit_entry['error'] = str(e)
            raise
        finally:
            self.audit_trail.append(audit_entry)
    
    def registrar_transferencia(self, cuenta_origen_id: int, cuenta_destino_id: int, monto: float, descripcion: str = None) -> tuple:
        """Registra transferencia con auditoría"""
        audit_entry = {
            'timestamp': datetime.now(),
            'operation': 'TRANSFERENCIA',
            'cuenta_origen_id': cuenta_origen_id,
            'cuenta_destino_id': cuenta_destino_id,
            'monto': monto,
            'descripcion': descripcion
        }
        try:
            result = self._service.registrar_transferencia(cuenta_origen_id, cuenta_destino_id, monto, descripcion)
            audit_entry['status'] = 'SUCCESS'
            return result
        except Exception as e:
            audit_entry['status'] = 'FAILED'
            audit_entry['error'] = str(e)
            raise
        finally:
            self.audit_trail.append(audit_entry)
    
    def _create_audit_entry(self, operation: str, cuenta_id: int, monto: float, categoria_id: int, descripcion: str) -> dict:
        """Crea una entrada de auditoría"""
        return {
            'timestamp': datetime.now(),
            'operation': operation,
            'cuenta_id': cuenta_id,
            'monto': monto,
            'categoria_id': categoria_id,
            'descripcion': descripcion
        }
    
    def get_audit_trail(self):
        """Obtiene el registro de auditoría"""
        return self.audit_trail
    
    def export_audit_trail(self, filepath: str):
        """Exporta el registro de auditoría a un archivo"""
        import json
        with open(filepath, 'w') as f:
            json.dump(self.audit_trail, f, indent=2, default=str)
