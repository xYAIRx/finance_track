# Interfaz del repositorio de Categoría (ISP, DIP, LSP)
from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.categoria import Categoria


class ICategoriaRepository(ABC):
    """Interfaz del repositorio de Categoría (ISP, DIP)"""
    
    @abstractmethod
    def crear(self, categoria: Categoria) -> Categoria:
        """Crea una nueva categoría"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, categoria_id: int) -> Optional[Categoria]:
        """Obtiene una categoría por su ID"""
        pass
    
    @abstractmethod
    def obtener_por_usuario(self, usuario_id: int) -> List[Categoria]:
        """Obtiene todas las categorías de un usuario"""
        pass
    
    @abstractmethod
    def obtener_por_tipo(self, usuario_id: int, tipo: str) -> List[Categoria]:
        """Obtiene categorías de un usuario por tipo"""
        pass
    
    @abstractmethod
    def actualizar(self, categoria: Categoria) -> Categoria:
        """Actualiza una categoría existente"""
        pass
    
    @abstractmethod
    def eliminar(self, categoria_id: int) -> bool:
        """Elimina una categoría"""
        pass
