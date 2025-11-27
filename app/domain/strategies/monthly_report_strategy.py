# Estrategia concreta para reportes mensuales
from app.domain.strategies.report_strategy import ReportStrategy
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from datetime import date
from typing import Dict, Any


class MonthlyReportStrategy(ReportStrategy):
    """
    Estrategia para generar reportes mensuales
    Calcula ingresos, gastos y balance del mes
    """
    
    def __init__(self, cuenta_repo: ICuentaRepository, transaccion_repo: ITransaccionRepository):
        self.cuenta_repo = cuenta_repo
        self.transaccion_repo = transaccion_repo
    
    def generate_report(self, **kwargs) -> Dict[str, Any]:
        """
        Genera reporte mensual
        Args:
            usuario_id: ID del usuario
            mes: Mes del reporte (opcional, default: mes actual)
            anio: Año del reporte (opcional, default: año actual)
        """
        usuario_id = kwargs.get('usuario_id')
        mes = kwargs.get('mes')
        anio = kwargs.get('anio')
        
        if mes is None or anio is None:
            hoy = date.today()
            mes = mes or hoy.month
            anio = anio or hoy.year
        
        # Calcular primer y último día del mes
        fecha_inicio = date(anio, mes, 1)
        if mes == 12:
            fecha_fin = date(anio + 1, 1, 1)
        else:
            fecha_fin = date(anio, mes + 1, 1)
        
        # Obtener todas las cuentas del usuario
        cuentas = self.cuenta_repo.obtener_por_usuario(usuario_id)
        
        total_ingresos = 0
        total_gastos = 0
        
        for cuenta in cuentas:
            transacciones = self.transaccion_repo.obtener_por_rango_fechas(
                cuenta.id, fecha_inicio, fecha_fin
            )
            total_ingresos += sum(t.monto for t in transacciones if t.es_ingreso())
            total_gastos += sum(t.monto for t in transacciones if t.es_gasto())
        
        return {
            'tipo_reporte': 'mensual',
            'mes': mes,
            'anio': anio,
            'total_ingresos': total_ingresos,
            'total_gastos': total_gastos,
            'balance': total_ingresos - total_gastos,
            'ahorro': total_ingresos - total_gastos
        }
