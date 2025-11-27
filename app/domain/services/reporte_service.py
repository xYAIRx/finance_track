# Servicio de dominio para reportes REFACTORIZADO con Strategy Pattern
from datetime import date
from typing import Dict
from app.domain.strategies.report_strategy import ReportStrategy
from app.domain.strategies.monthly_report_strategy import MonthlyReportStrategy
from app.domain.strategies.category_report_strategy import CategoryReportStrategy
from app.domain.strategies.account_report_strategy import AccountReportStrategy
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from app.domain.repositories.i_categoria_repo import ICategoriaRepository


class ReporteService:
    """
    Servicio de dominio para generar reportes
    Refactorizado con Strategy Pattern para diferentes tipos de reportes
    """
    
    def __init__(self, transaccion_repo: ITransaccionRepository, cuenta_repo: ICuentaRepository, categoria_repo: ICategoriaRepository):
        self.transaccion_repo = transaccion_repo
        self.cuenta_repo = cuenta_repo
        self.categoria_repo = categoria_repo
        
        # Estrategias disponibles (Strategy Pattern)
        self._strategies = {
            'mensual': MonthlyReportStrategy(cuenta_repo, transaccion_repo),
            'categoria': CategoryReportStrategy(categoria_repo, transaccion_repo),
            'patrimonio': AccountReportStrategy(cuenta_repo)
        }
        self._current_strategy: ReportStrategy = None
    
    def set_strategy(self, strategy_name: str):
        """Establece la estrategia de reporte a usar (Strategy Pattern)"""
        if strategy_name in self._strategies:
            self._current_strategy = self._strategies[strategy_name]
        else:
            raise ValueError(f"Estrategia '{strategy_name}' no encontrada")
    
    def generate_report(self, **kwargs) -> Dict:
        """Genera un reporte usando la estrategia actual"""
        if not self._current_strategy:
            raise ValueError("No se ha establecido una estrategia de reporte")
        return self._current_strategy.generate_report(**kwargs)
    
    # Métodos de conveniencia que usan las estrategias
    def calcular_resumen_mensual(self, usuario_id: int, mes: int = None, anio: int = None) -> Dict:
        """Genera reporte mensual"""
        self.set_strategy('mensual')
        return self.generate_report(usuario_id=usuario_id, mes=mes, anio=anio)
    
    def calcular_gastos_por_categoria(self, usuario_id: int, fecha_inicio: date = None, fecha_fin: date = None) -> Dict:
        """Genera reporte por categoría"""
        self.set_strategy('categoria')
        result = self.generate_report(usuario_id=usuario_id, fecha_inicio=fecha_inicio, fecha_fin=fecha_fin)
        return result.get('categorias', [])
    
    def calcular_patrimonio_neto(self, usuario_id: int) -> Dict:
        """Genera reporte de patrimonio"""
        self.set_strategy('patrimonio')
        return self.generate_report(usuario_id=usuario_id)
    
    # Método legacy para compatibilidad
    def calcular_balance_cuenta(self, cuenta_id: int, fecha_inicio: date = None, fecha_fin: date = None) -> Dict:
        """Calcula el balance de una cuenta en un periodo"""
        from datetime import timedelta
        if fecha_fin is None:
            fecha_fin = date.today()
        if fecha_inicio is None:
            fecha_inicio = fecha_fin - timedelta(days=30)
        
        transacciones = self.transaccion_repo.obtener_por_rango_fechas(cuenta_id, fecha_inicio, fecha_fin)
        
        total_ingresos = sum(t.monto for t in transacciones if t.es_ingreso())
        total_gastos = sum(t.monto for t in transacciones if t.es_gasto())
        balance = total_ingresos - total_gastos
        
        return {
            'cuenta_id': cuenta_id,
            'fecha_inicio': fecha_inicio,
            'fecha_fin': fecha_fin,
            'total_ingresos': total_ingresos,
            'total_gastos': total_gastos,
            'balance': balance,
            'num_transacciones': len(transacciones)
        }
