# Servicio de dominio para presupuestos (SRP, OCP, DRY, KISS)
# Validación de presupuestos
from datetime import date, timedelta
from typing import List, Dict
from app.domain.models.presupuesto import Presupuesto
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.domain.exceptions import BudgetExceededException


class PresupuestoService:
    """Servicio de dominio para gestionar presupuestos (SRP, OCP)"""
    
    def __init__(self, transaccion_repo: ITransaccionRepository):
        self.transaccion_repo = transaccion_repo
    
    def verificar_presupuesto(self, presupuesto: Presupuesto, lanzar_excepcion: bool = False) -> Dict:
        """Verifica el estado de un presupuesto (SRP)"""
        # Obtener transacciones de la categoría en el periodo
        transacciones = self.transaccion_repo.obtener_por_categoria(
            presupuesto.categoria_id,
            presupuesto.fecha_inicio,
            presupuesto.fecha_fin
        )
        
        # Calcular total gastado
        total_gastado = sum(t.monto for t in transacciones if t.es_gasto())
        
        # Calcular porcentaje usado
        porcentaje_usado = presupuesto.porcentaje_usado(total_gastado)
        
        # Verificar si está excedido
        esta_excedido = presupuesto.esta_excedido(total_gastado)
        
        if esta_excedido and lanzar_excepcion:
            raise BudgetExceededException(
                f"Presupuesto excedido: ${total_gastado:.2f} de ${presupuesto.monto_limite:.2f}"
            )
        
        return {
            'presupuesto_id': presupuesto.id,
            'categoria_id': presupuesto.categoria_id,
            'monto_limite': presupuesto.monto_limite,
            'monto_gastado': total_gastado,
            'monto_disponible': max(0, presupuesto.monto_limite - total_gastado),
            'porcentaje_usado': porcentaje_usado,
            'esta_excedido': esta_excedido,
            'esta_activo': presupuesto.esta_activo(),
            'num_transacciones': len(transacciones)
        }
    
    def verificar_multiples_presupuestos(self, presupuestos: List[Presupuesto]) -> List[Dict]:
        """Verifica el estado de múltiples presupuestos (DRY)"""
        return [self.verificar_presupuesto(p) for p in presupuestos]
    
    def obtener_presupuestos_en_riesgo(self, presupuestos: List[Presupuesto], umbral: float = 80.0) -> List[Dict]:
        """Obtiene presupuestos que están en riesgo (>= umbral%) (SRP)"""
        estados = self.verificar_multiples_presupuestos(presupuestos)
        return [e for e in estados if e['porcentaje_usado'] >= umbral and e['esta_activo']]
    
    def obtener_presupuestos_excedidos(self, presupuestos: List[Presupuesto]) -> List[Dict]:
        """Obtiene presupuestos que están excedidos (KISS)"""
        estados = self.verificar_multiples_presupuestos(presupuestos)
        return [e for e in estados if e['esta_excedido'] and e['esta_activo']]
    
    def calcular_proyeccion_gasto(self, presupuesto: Presupuesto) -> Dict:
        """Calcula la proyección de gasto basado en el consumo actual (SRP)"""
        estado = self.verificar_presupuesto(presupuesto)
        
        # Calcular días transcurridos y totales
        hoy = date.today()
        dias_transcurridos = (hoy - presupuesto.fecha_inicio).days + 1
        dias_totales = (presupuesto.fecha_fin - presupuesto.fecha_inicio).days + 1
        
        if dias_transcurridos <= 0:
            return {
                **estado,
                'proyeccion_final': 0,
                'excederia_presupuesto': False
            }
        
        # Calcular gasto promedio diario
        gasto_promedio_diario = estado['monto_gastado'] / dias_transcurridos
        
        # Proyectar gasto final
        proyeccion_final = gasto_promedio_diario * dias_totales
        
        return {
            **estado,
            'dias_transcurridos': dias_transcurridos,
            'dias_totales': dias_totales,
            'gasto_promedio_diario': gasto_promedio_diario,
            'proyeccion_final': proyeccion_final,
            'excederia_presupuesto': proyeccion_final > presupuesto.monto_limite
        }
