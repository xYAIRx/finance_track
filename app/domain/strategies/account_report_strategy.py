# Estrategia concreta para reportes por cuenta
from app.domain.strategies.report_strategy import ReportStrategy
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from typing import Dict, Any


class AccountReportStrategy(ReportStrategy):
    """
    Estrategia para generar reportes de patrimonio por cuenta
    Muestra el desglose de todas las cuentas del usuario
    """
    
    def __init__(self, cuenta_repo: ICuentaRepository):
        self.cuenta_repo = cuenta_repo
    
    def generate_report(self, **kwargs) -> Dict[str, Any]:
        """
        Genera reporte de patrimonio
        Args:
            usuario_id: ID del usuario
        """
        usuario_id = kwargs.get('usuario_id')
        cuentas = self.cuenta_repo.obtener_por_usuario(usuario_id)
        
        total = sum(cuenta.saldo for cuenta in cuentas)
        
        return {
            'tipo_reporte': 'patrimonio',
            'usuario_id': usuario_id,
            'num_cuentas': len(cuentas),
            'patrimonio_neto': total,
            'cuentas': [
                {
                    'id': cuenta.id,
                    'nombre': cuenta.nombre,
                    'tipo': cuenta.tipo,
                    'saldo': cuenta.saldo,
                    'moneda': cuenta.moneda
                }
                for cuenta in cuentas
            ]
        }
