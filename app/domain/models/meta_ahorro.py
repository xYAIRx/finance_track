# Entidad Meta de Ahorro (SRP, DRY, KISS)
from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class MetaAhorro:
    """Entidad de dominio para Meta de Ahorro"""
    id: Optional[int]
    usuario_id: int
    nombre: str
    monto_objetivo: float
    monto_actual: float = 0.0
    fecha_objetivo: Optional[date] = None
    fecha_creacion: Optional[datetime] = None
    
    def __post_init__(self):
        """Validación de datos (SRP)"""
        if not self.nombre or len(self.nombre.strip()) == 0:
            raise ValueError("El nombre de la meta no puede estar vacío")
        
        if self.monto_objetivo <= 0:
            raise ValueError("El monto objetivo debe ser mayor a 0")
        
        if self.monto_actual < 0:
            raise ValueError("El monto actual no puede ser negativo")
        
        if self.usuario_id is None or self.usuario_id <= 0:
            raise ValueError("ID de usuario inválido")
    
    def agregar_ahorro(self, monto: float):
        """Agrega un monto al ahorro actual (SRP)"""
        if monto <= 0:
            raise ValueError("El monto a agregar debe ser mayor a 0")
        self.monto_actual += monto
    
    def porcentaje_completado(self) -> float:
        """Calcula el porcentaje completado de la meta (SRP)"""
        if self.monto_objetivo == 0:
            return 0.0
        return (self.monto_actual / self.monto_objetivo) * 100
    
    def esta_completada(self) -> bool:
        """Verifica si la meta está completada (KISS)"""
        return self.monto_actual >= self.monto_objetivo
    
    def monto_faltante(self) -> float:
        """Calcula el monto faltante para completar la meta (KISS)"""
        faltante = self.monto_objetivo - self.monto_actual
        return max(0, faltante)
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario (DRY)"""
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'nombre': self.nombre,
            'monto_objetivo': self.monto_objetivo,
            'monto_actual': self.monto_actual,
            'fecha_objetivo': self.fecha_objetivo.isoformat() if self.fecha_objetivo else None,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'MetaAhorro':
        """Crea una instancia desde un diccionario (DRY)"""
        fecha_objetivo = None
        if data.get('fecha_objetivo'):
            if isinstance(data['fecha_objetivo'], str):
                fecha_objetivo = date.fromisoformat(data['fecha_objetivo'])
            else:
                fecha_objetivo = data['fecha_objetivo']
        
        fecha_creacion = None
        if data.get('fecha_creacion'):
            if isinstance(data['fecha_creacion'], str):
                fecha_creacion = datetime.fromisoformat(data['fecha_creacion'])
            else:
                fecha_creacion = data['fecha_creacion']
        
        return cls(
            id=data.get('id'),
            usuario_id=data['usuario_id'],
            nombre=data['nombre'],
            monto_objetivo=data['monto_objetivo'],
            monto_actual=data.get('monto_actual', 0.0),
            fecha_objetivo=fecha_objetivo,
            fecha_creacion=fecha_creacion
        )
