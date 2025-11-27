# Entidad Categoría (SRP, DRY, KISS)
from dataclasses import dataclass
from typing import Optional


@dataclass
class Categoria:
    """Entidad de dominio para Categoría"""
    id: Optional[int]
    usuario_id: int
    nombre: str
    tipo: str  # 'Ingreso' o 'Gasto'
    color: Optional[str] = None
    
    def __post_init__(self):
        """Validación de datos (SRP)"""
        if not self.nombre or len(self.nombre.strip()) == 0:
            raise ValueError("El nombre de la categoría no puede estar vacío")
        
        if self.tipo not in ['Ingreso', 'Gasto']:
            raise ValueError("El tipo debe ser 'Ingreso' o 'Gasto'")
        
        if self.usuario_id is None or self.usuario_id <= 0:
            raise ValueError("ID de usuario inválido")
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario (DRY)"""
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'nombre': self.nombre,
            'tipo': self.tipo,
            'color': self.color
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Categoria':
        """Crea una instancia desde un diccionario (DRY)"""
        return cls(
            id=data.get('id'),
            usuario_id=data['usuario_id'],
            nombre=data['nombre'],
            tipo=data['tipo'],
            color=data.get('color')
        )
