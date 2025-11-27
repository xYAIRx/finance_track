# Entidad Transacción (SRP, DRY, KISS)
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Transaccion:
    """Entidad de dominio para Transacción"""
    id: Optional[int]
    cuenta_id: int
    categoria_id: Optional[int]
    tipo: str  # 'Ingreso', 'Gasto', 'Transferencia'
    monto: float
    descripcion: Optional[str] = None
    fecha: Optional[datetime] = None
    
    def __post_init__(self):
        """Validación de datos (SRP)"""
        if self.tipo not in ['Ingreso', 'Gasto', 'Transferencia']:
            raise ValueError("Tipo de transacción inválido")
        
        if self.monto <= 0:
            raise ValueError("El monto debe ser mayor a 0")
        
        if self.cuenta_id is None or self.cuenta_id <= 0:
            raise ValueError("ID de cuenta inválido")
        
        if self.fecha is None:
            self.fecha = datetime.now()
    
    def es_ingreso(self) -> bool:
        """Verifica si es un ingreso (KISS)"""
        return self.tipo == 'Ingreso'
    
    def es_gasto(self) -> bool:
        """Verifica si es un gasto (KISS)"""
        return self.tipo == 'Gasto'
    
    def es_transferencia(self) -> bool:
        """Verifica si es una transferencia (KISS)"""
        return self.tipo == 'Transferencia'
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario (DRY)"""
        return {
            'id': self.id,
            'cuenta_id': self.cuenta_id,
            'categoria_id': self.categoria_id,
            'tipo': self.tipo,
            'monto': self.monto,
            'descripcion': self.descripcion,
            'fecha': self.fecha.isoformat() if self.fecha else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Transaccion':
        """Crea una instancia desde un diccionario (DRY)"""
        fecha = None
        if data.get('fecha'):
            if isinstance(data['fecha'], str):
                fecha = datetime.fromisoformat(data['fecha'])
            else:
                fecha = data['fecha']
        
        return cls(
            id=data.get('id'),
            cuenta_id=data['cuenta_id'],
            categoria_id=data.get('categoria_id'),
            tipo=data['tipo'],
            monto=data['monto'],
            descripcion=data.get('descripcion'),
            fecha=fecha
        )
