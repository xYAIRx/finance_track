# Comando concreto para transferencias
from app.domain.commands.transaction_command import TransactionCommand
from app.domain.models.transaccion import Transaccion
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from app.domain.exceptions import ValidationException, InsufficientFundsException
from typing import Tuple


class TransferCommand(TransactionCommand):
    """
    Comando para registrar una transferencia entre cuentas
    Encapsula la lógica de transferencia y permite deshacer
    """
    
    def __init__(self,
                 cuenta_origen_id: int,
                 cuenta_destino_id: int,
                 monto: float,
                 transaccion_repo: ITransaccionRepository,
                 cuenta_repo: ICuentaRepository,
                 descripcion: str = None):
        self.cuenta_origen_id = cuenta_origen_id
        self.cuenta_destino_id = cuenta_destino_id
        self.monto = monto
        self.descripcion = descripcion
        self.transaccion_repo = transaccion_repo
        self.cuenta_repo = cuenta_repo
        self.transaccion_salida = None
        self.transaccion_entrada = None
    
    def execute(self) -> Transaccion:
        """Ejecuta la transferencia"""
        # Validar cuentas
        cuenta_origen = self.cuenta_repo.obtener_por_id(self.cuenta_origen_id)
        cuenta_destino = self.cuenta_repo.obtener_por_id(self.cuenta_destino_id)
        
        if not cuenta_origen:
            raise ValidationException(f"Cuenta origen {self.cuenta_origen_id} no encontrada")
        if not cuenta_destino:
            raise ValidationException(f"Cuenta destino {self.cuenta_destino_id} no encontrada")
        
        # Verificar fondos
        if not cuenta_origen.puede_retirar(self.monto):
            raise InsufficientFundsException(f"Fondos insuficientes en cuenta {cuenta_origen.nombre}")
        
        # Crear transacción de salida
        trans_salida = Transaccion(
            id=None,
            cuenta_id=self.cuenta_origen_id,
            categoria_id=None,
            tipo='Transferencia',
            monto=self.monto,
            descripcion=f"Transferencia a {cuenta_destino.nombre}: {self.descripcion or ''}"
        )
        
        # Crear transacción de entrada
        trans_entrada = Transaccion(
            id=None,
            cuenta_id=self.cuenta_destino_id,
            categoria_id=None,
            tipo='Transferencia',
            monto=self.monto,
            descripcion=f"Transferencia desde {cuenta_origen.nombre}: {self.descripcion or ''}"
        )
        
        # Guardar transacciones
        self.transaccion_salida = self.transaccion_repo.crear(trans_salida)
        self.transaccion_entrada = self.transaccion_repo.crear(trans_entrada)
        
        # Actualizar saldos
        self.cuenta_repo.actualizar_saldo(self.cuenta_origen_id, -self.monto)
        self.cuenta_repo.actualizar_saldo(self.cuenta_destino_id, self.monto)
        
        return self.transaccion_salida
    
    def undo(self) -> bool:
        """Deshace la transferencia"""
        if self.transaccion_salida and self.transaccion_entrada:
            # Revertir saldos
            self.cuenta_repo.actualizar_saldo(self.cuenta_origen_id, self.monto)
            self.cuenta_repo.actualizar_saldo(self.cuenta_destino_id, -self.monto)
            # Eliminar transacciones
            self.transaccion_repo.eliminar(self.transaccion_salida.id)
            self.transaccion_repo.eliminar(self.transaccion_entrada.id)
            return True
        return False
    
    def get_description(self) -> str:
        return f"Transferencia: ${self.monto:.2f}"
