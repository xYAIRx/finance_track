# Entidad Usuario (SRP, DRY, KISS)
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Usuario:
    """Entidad de dominio para Usuario"""
    id: Optional[int]
    nombre: str
    email: str
    password_hash: str
    fecha_creacion: Optional[datetime] = None
    
    def __post_init__(self):
        """Validación de datos (SRP)"""
        if not self.nombre or len(self.nombre.strip()) == 0:
            raise ValueError("El nombre no puede estar vacío")
        
        if not self.email or '@' not in self.email:
            raise ValueError("Email inválido")
        
        if not self.password_hash:
            raise ValueError("El hash de contraseña es requerido")
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario (DRY)"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'email': self.email,
            'password_hash': self.password_hash,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Usuario':
        """Crea una instancia desde un diccionario (DRY)"""
        fecha_creacion = None
        if data.get('fecha_creacion'):
            if isinstance(data['fecha_creacion'], str):
                fecha_creacion = datetime.fromisoformat(data['fecha_creacion'])
            else:
                fecha_creacion = data['fecha_creacion']
        
        return cls(
            id=data.get('id'),
            nombre=data['nombre'],
            email=data['email'],
            password_hash=data['password_hash'],
            fecha_creacion=fecha_creacion
        )
