# Entidad Cuenta (SRP, DRY, KISS)
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Cuenta:
    """Entidad de dominio para Cuenta"""
    id: Optional[int]
    usuario_id: int
    nombre: str
    tipo: str
    saldo: float = 0.0
    moneda: str = 'USD'
    fecha_creacion: Optional[datetime] = None
    
    def __post_init__(self):
        """Validación de datos (SRP)"""
        if not self.nombre or len(self.nombre.strip()) == 0:
            raise ValueError("El nombre de la cuenta no puede estar vacío")
        
        if not self.tipo:
            raise ValueError("El tipo de cuenta es requerido")
        
        if self.usuario_id is None or self.usuario_id <= 0:
            raise ValueError("ID de usuario inválido")
    
    def actualizar_saldo(self, monto: float):
        """Actualiza el saldo de la cuenta (SRP)"""
        self.saldo += monto
    
    def puede_retirar(self, monto: float) -> bool:
        """Verifica si se puede retirar el monto (SRP)"""
        return self.saldo >= monto
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario (DRY)"""
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'nombre': self.nombre,
            'tipo': self.tipo,
            'saldo': self.saldo,
            'moneda': self.moneda,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Cuenta':
        """Crea una instancia desde un diccionario (DRY)"""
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
            tipo=data['tipo'],
            saldo=data.get('saldo', 0.0),
            moneda=data.get('moneda', 'USD'),
            fecha_creacion=fecha_creacion
        )
