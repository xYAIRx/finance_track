# Estrategia concreta para reportes por categoría
from app.domain.strategies.report_strategy import ReportStrategy
from app.domain.repositories.i_categoria_repo import ICategoriaRepository
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from datetime import date, timedelta
from typing import Dict, Any, List


class CategoryReportStrategy(ReportStrategy):
    """
    Estrategia para generar reportes por categoría
    Agrupa gastos por categoría en un periodo
    """
    
    def __init__(self, categoria_repo: ICategoriaRepository, transaccion_repo: ITransaccionRepository):
        self.categoria_repo = categoria_repo
        self.transaccion_repo = transaccion_repo
    
    def generate_report(self, **kwargs) -> Dict[str, Any]:
        """
        Genera reporte por categoría
        Args:
            usuario_id: ID del usuario
            fecha_inicio: Fecha de inicio (opcional)
            fecha_fin: Fecha de fin (opcional)
        """
        usuario_id = kwargs.get('usuario_id')
        fecha_fin = kwargs.get('fecha_fin') or date.today()
        fecha_inicio = kwargs.get('fecha_inicio') or (fecha_fin - timedelta(days=30))
        
        categorias = self.categoria_repo.obtener_por_tipo(usuario_id, 'Gasto')
        resultado = []
        
        for categoria in categorias:
            transacciones = self.transaccion_repo.obtener_por_categoria(
                categoria.id, fecha_inicio, fecha_fin
            )
            total = sum(t.monto for t in transacciones if t.es_gasto())
            
            if total > 0:
                resultado.append({
                    'categoria_id': categoria.id,
                    'categoria_nombre': categoria.nombre,
                    'categoria_color': categoria.color,
                    'total': total,
                    'num_transacciones': len(transacciones)
                })
        
        # Ordenar por total descendente
        resultado.sort(key=lambda x: x['total'], reverse=True)
        
        return {
            'tipo_reporte': 'por_categoria',
            'fecha_inicio': fecha_inicio,
            'fecha_fin': fecha_fin,
            'categorias': resultado,
            'total_general': sum(c['total'] for c in resultado)
        }
