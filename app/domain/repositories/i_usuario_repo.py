# Interfaz del repositorio de Usuario (ISP, DIP, LSP)
from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.usuario import Usuario


class IUsuarioRepository(ABC):
    """Interfaz del repositorio de Usuario (ISP, DIP)"""
    
    @abstractmethod
    def crear(self, usuario: Usuario) -> Usuario:
        """Crea un nuevo usuario"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, usuario_id: int) -> Optional[Usuario]:
        """Obtiene un usuario por su ID"""
        pass
    
    @abstractmethod
    def obtener_por_email(self, email: str) -> Optional[Usuario]:
        """Obtiene un usuario por su email"""
        pass
    
    @abstractmethod
    def obtener_todos(self) -> List[Usuario]:
        """Obtiene todos los usuarios"""
        pass
    
    @abstractmethod
    def actualizar(self, usuario: Usuario) -> Usuario:
        """Actualiza un usuario existente"""
        pass
    
    @abstractmethod
    def eliminar(self, usuario_id: int) -> bool:
        """Elimina un usuario"""
        pass
