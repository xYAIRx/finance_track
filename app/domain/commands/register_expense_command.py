# Comando concreto para registrar gastos
from app.domain.commands.transaction_command import TransactionCommand
from app.domain.models.transaccion import Transaccion
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from app.domain.exceptions import ValidationException, InsufficientFundsException


class RegisterExpenseCommand(TransactionCommand):
    """
    Comando para registrar un gasto
    Encapsula la lógica de registro y permite deshacer
    """
    
    def __init__(self,
                 cuenta_id: int,
                 monto: float,
                 transaccion_repo: ITransaccionRepository,
                 cuenta_repo: ICuentaRepository,
                 categoria_id: int = None,
                 descripcion: str = None):
        self.cuenta_id = cuenta_id
        self.monto = monto
        self.categoria_id = categoria_id
        self.descripcion = descripcion
        self.transaccion_repo = transaccion_repo
        self.cuenta_repo = cuenta_repo
        self.transaccion_creada = None
    
    def execute(self) -> Transaccion:
        """Ejecuta el registro de gasto"""
        # Validar cuenta
        cuenta = self.cuenta_repo.obtener_por_id(self.cuenta_id)
        if not cuenta:
            raise ValidationException(f"Cuenta {self.cuenta_id} no encontrada")
        
        # Verificar fondos
        if not cuenta.puede_retirar(self.monto):
            raise InsufficientFundsException(f"Fondos insuficientes en cuenta {cuenta.nombre}")
        
        # Crear transacción
        transaccion = Transaccion(
            id=None,
            cuenta_id=self.cuenta_id,
            categoria_id=self.categoria_id,
            tipo='Gasto',
            monto=self.monto,
            descripcion=self.descripcion
        )
        
        # Guardar transacción
        self.transaccion_creada = self.transaccion_repo.crear(transaccion)
        
        # Actualizar saldo (restar)
        self.cuenta_repo.actualizar_saldo(self.cuenta_id, -self.monto)
        
        return self.transaccion_creada
    
    def undo(self) -> bool:
        """Deshace el gasto"""
        if self.transaccion_creada:
            # Revertir saldo (sumar)
            self.cuenta_repo.actualizar_saldo(self.cuenta_id, self.monto)
            # Eliminar transacción
            self.transaccion_repo.eliminar(self.transaccion_creada.id)
            return True
        return False
    
    def get_description(self) -> str:
        return f"Registrar gasto: ${self.monto:.2f}"
