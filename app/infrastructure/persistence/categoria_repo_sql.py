# Implementación SQL del repositorio de Categoría
# Implementa ICategoriaRepository
from typing import List, Optional
from app.domain.models.categoria import Categoria
from app.domain.repositories.i_categoria_repo import ICategoriaRepository
from app.domain.exceptions import EntityNotFoundException
from config.database import DatabaseConfig


class CategoriaRepositorySQL(ICategoriaRepository):
    """Implementación SQL del repositorio de Categoría (LSP, DIP)"""
    
    def __init__(self, db_config: DatabaseConfig):
        self.db_config = db_config
    
    def crear(self, categoria: Categoria) -> Categoria:
        """Crea una nueva categoría"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO categorias (usuario_id, nombre, tipo, color)
                VALUES (?, ?, ?, ?)
            ''', (categoria.usuario_id, categoria.nombre, categoria.tipo, categoria.color))
            
            categoria.id = cursor.lastrowid
            return categoria
    
    def obtener_por_id(self, categoria_id: int) -> Optional[Categoria]:
        """Obtiene una categoría por su ID"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM categorias WHERE id = ?', (categoria_id,))
            row = cursor.fetchone()
            
            if row:
                return Categoria.from_dict(dict(row))
            return None
    
    def obtener_por_usuario(self, usuario_id: int) -> List[Categoria]:
        """Obtiene todas las categorías de un usuario"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM categorias WHERE usuario_id = ?', (usuario_id,))
            rows = cursor.fetchall()
            
            return [Categoria.from_dict(dict(row)) for row in rows]
    
    def obtener_por_tipo(self, usuario_id: int, tipo: str) -> List[Categoria]:
        """Obtiene categorías de un usuario por tipo"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM categorias 
                WHERE usuario_id = ? AND tipo = ?
            ''', (usuario_id, tipo))
            rows = cursor.fetchall()
            
            return [Categoria.from_dict(dict(row)) for row in rows]
    
    def actualizar(self, categoria: Categoria) -> Categoria:
        """Actualiza una categoría existente"""
        if not categoria.id:
            raise ValueError("La categoría debe tener un ID para actualizar")
        
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE categorias
                SET nombre = ?, tipo = ?, color = ?
                WHERE id = ?
            ''', (categoria.nombre, categoria.tipo, categoria.color, categoria.id))
            
            if cursor.rowcount == 0:
                raise EntityNotFoundException(f"Categoría {categoria.id} no encontrada")
            
            return categoria
    
    def eliminar(self, categoria_id: int) -> bool:
        """Elimina una categoría"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM categorias WHERE id = ?', (categoria_id,))
            return cursor.rowcount > 0
