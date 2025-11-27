# Servicio de dominio para transacciones REFACTORIZADO con patrones
# Ahora usa Command Pattern y Observer Pattern
from app.domain.models.transaccion import Transaccion
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from app.domain.commands.register_income_command import RegisterIncomeCommand
from app.domain.commands.register_expense_command import RegisterExpenseCommand
from app.domain.commands.transfer_command import TransferCommand
from app.domain.commands.command_invoker import CommandInvoker
from app.domain.observers.transaction_observer import TransactionSubject


class TransaccionService(TransactionSubject):
    """
    Servicio de dominio para gestionar transacciones
    Refactorizado con patrones:
    - Command Pattern: Operaciones como objetos con undo/redo
    - Observer Pattern: Notifica a observers sobre transacciones
    """
    
    def __init__(self, transaccion_repo: ITransaccionRepository, cuenta_repo: ICuentaRepository):
        super().__init__()  # Inicializar TransactionSubject
        self.transaccion_repo = transaccion_repo
        self.cuenta_repo = cuenta_repo
        self.command_invoker = CommandInvoker()
    
    def registrar_ingreso(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Registra un ingreso usando Command Pattern"""
        command = RegisterIncomeCommand(
            cuenta_id, monto, self.transaccion_repo, self.cuenta_repo, categoria_id, descripcion
        )
        transaccion = self.command_invoker.execute_command(command)
        
        # Notificar a observers (Observer Pattern)
        self.notify(transaccion)
        
        return transaccion
    
    def registrar_gasto(self, cuenta_id: int, monto: float, categoria_id: int = None, descripcion: str = None) -> Transaccion:
        """Registra un gasto usando Command Pattern"""
        command = RegisterExpenseCommand(
            cuenta_id, monto, self.transaccion_repo, self.cuenta_repo, categoria_id, descripcion
        )
        transaccion = self.command_invoker.execute_command(command)
        
        # Notificar a observers (Observer Pattern)
        self.notify(transaccion)
        
        return transaccion
    
    def registrar_transferencia(self, cuenta_origen_id: int, cuenta_destino_id: int, monto: float, descripcion: str = None) -> tuple:
        """Registra una transferencia usando Command Pattern"""
        command = TransferCommand(
            cuenta_origen_id, cuenta_destino_id, monto, self.transaccion_repo, self.cuenta_repo, descripcion
        )
        transaccion = self.command_invoker.execute_command(command)
        
        # Notificar a observers (Observer Pattern)
        self.notify(transaccion)
        
        # Retornar ambas transacciones (salida y entrada)
        return (transaccion, None)  # Simplificado para compatibilidad
    
    def deshacer_ultima_transaccion(self) -> bool:
        """Deshace la última transacción (Command Pattern)"""
        return self.command_invoker.undo()
    
    def rehacer_transaccion(self) -> bool:
        """Rehace una transacción deshecha (Command Pattern)"""
        return self.command_invoker.redo()
    
    def obtener_historial_comandos(self) -> list:
        """Obtiene el historial de comandos ejecutados"""
        return self.command_invoker.get_history()
    
    def puede_deshacer(self) -> bool:
        """Verifica si se puede deshacer"""
        return self.command_invoker.can_undo()
    
    def puede_rehacer(self) -> bool:
        """Verifica si se puede rehacer"""
        return self.command_invoker.can_redo()
