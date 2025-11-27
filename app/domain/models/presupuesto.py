# Entidad Presupuesto (SRP, DRY, KISS)
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Presupuesto:
    """Entidad de dominio para Presupuesto"""
    id: Optional[int]
    usuario_id: int
    categoria_id: int
    monto_limite: float
    periodo: str  # 'Semanal', 'Mensual', 'Trimestral', 'Anual'
    fecha_inicio: date
    fecha_fin: date
    
    def __post_init__(self):
        """Validación de datos (SRP)"""
        if self.monto_limite <= 0:
            raise ValueError("El monto límite debe ser mayor a 0")
        
        if self.periodo not in ['Semanal', 'Mensual', 'Trimestral', 'Anual']:
            raise ValueError("Periodo inválido")
        
        if self.fecha_inicio >= self.fecha_fin:
            raise ValueError("La fecha de inicio debe ser anterior a la fecha de fin")
        
        if self.usuario_id is None or self.usuario_id <= 0:
            raise ValueError("ID de usuario inválido")
        
        if self.categoria_id is None or self.categoria_id <= 0:
            raise ValueError("ID de categoría inválido")
    
    def esta_activo(self, fecha_actual: date = None) -> bool:
        """Verifica si el presupuesto está activo (SRP)"""
        if fecha_actual is None:
            fecha_actual = date.today()
        return self.fecha_inicio <= fecha_actual <= self.fecha_fin
    
    def porcentaje_usado(self, monto_gastado: float) -> float:
        """Calcula el porcentaje usado del presupuesto (SRP)"""
        if self.monto_limite == 0:
            return 0.0
        return (monto_gastado / self.monto_limite) * 100
    
    def esta_excedido(self, monto_gastado: float) -> bool:
        """Verifica si el presupuesto está excedido (KISS)"""
        return monto_gastado > self.monto_limite
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario (DRY)"""
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'categoria_id': self.categoria_id,
            'monto_limite': self.monto_limite,
            'periodo': self.periodo,
            'fecha_inicio': self.fecha_inicio.isoformat() if self.fecha_inicio else None,
            'fecha_fin': self.fecha_fin.isoformat() if self.fecha_fin else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Presupuesto':
        """Crea una instancia desde un diccionario (DRY)"""
        fecha_inicio = data['fecha_inicio']
        if isinstance(fecha_inicio, str):
            fecha_inicio = date.fromisoformat(fecha_inicio)
        
        fecha_fin = data['fecha_fin']
        if isinstance(fecha_fin, str):
            fecha_fin = date.fromisoformat(fecha_fin)
        
        return cls(
            id=data.get('id'),
            usuario_id=data['usuario_id'],
            categoria_id=data['categoria_id'],
            monto_limite=data['monto_limite'],
            periodo=data['periodo'],
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin
        )
