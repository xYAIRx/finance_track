# Observer concreto para presupuestos
from app.domain.observers.transaction_observer import TransactionObserver
from app.domain.models.transaccion import Transaccion
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.domain.repositories.i_categoria_repo import ICategoriaRepository
from datetime import date


class BudgetObserver(TransactionObserver):
    """
    Observer concreto que monitorea presupuestos
    Se activa cuando se registra un gasto y verifica límites
    """
    
    def __init__(self, transaccion_repo: ITransaccionRepository, categoria_repo: ICategoriaRepository):
        self.transaccion_repo = transaccion_repo
        self.categoria_repo = categoria_repo
        self.alerts = []
    
    def update(self, transaction: Transaccion) -> None:
        """
        Verifica si la transacción excede presupuestos
        """
        if transaction.es_gasto() and transaction.categoria_id:
            # Obtener total gastado en la categoría este mes
            hoy = date.today()
            inicio_mes = date(hoy.year, hoy.month, 1)
            
            transacciones = self.transaccion_repo.obtener_por_categoria(
                transaction.categoria_id,
                inicio_mes,
                hoy
            )
            
            total_gastado = sum(t.monto for t in transacciones if t.es_gasto())
            
            # Aquí se podría verificar contra un presupuesto definido
            # Por ahora solo registramos el total
            self.alerts.append({
                'categoria_id': transaction.categoria_id,
                'total_gastado': total_gastado,
                'fecha': hoy
            })
            
            print(f"[BudgetObserver] Gasto registrado: ${transaction.monto:.2f} - Total en categoría: ${total_gastado:.2f}")
