# Implementación SQL del repositorio de Usuario
# Implementa IUsuarioRepository
from typing import List, Optional
from datetime import datetime
from app.domain.models.usuario import Usuario
from app.domain.repositories.i_usuario_repo import IUsuarioRepository
from app.domain.exceptions import EntityNotFoundException, DuplicateEntityException
from config.database import DatabaseConfig


class UsuarioRepositorySQL(IUsuarioRepository):
    """Implementación SQL del repositorio de Usuario (LSP, DIP)"""
    
    def __init__(self, db_config: DatabaseConfig):
        self.db_config = db_config
    
    def crear(self, usuario: Usuario) -> Usuario:
        """Crea un nuevo usuario"""
        # Verificar que el email no exista
        if self.obtener_por_email(usuario.email):
            raise DuplicateEntityException(f"El email {usuario.email} ya está registrado")
        
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO usuarios (nombre, email, password_hash)
                VALUES (?, ?, ?)
            ''', (usuario.nombre, usuario.email, usuario.password_hash))
            
            usuario.id = cursor.lastrowid
            usuario.fecha_creacion = datetime.now()
            return usuario
    
    def obtener_por_id(self, usuario_id: int) -> Optional[Usuario]:
        """Obtiene un usuario por su ID"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM usuarios WHERE id = ?', (usuario_id,))
            row = cursor.fetchone()
            
            if row:
                return Usuario.from_dict(dict(row))
            return None
    
    def obtener_por_email(self, email: str) -> Optional[Usuario]:
        """Obtiene un usuario por su email"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM usuarios WHERE email = ?', (email,))
            row = cursor.fetchone()
            
            if row:
                return Usuario.from_dict(dict(row))
            return None
    
    def obtener_todos(self) -> List[Usuario]:
        """Obtiene todos los usuarios"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM usuarios')
            rows = cursor.fetchall()
            
            return [Usuario.from_dict(dict(row)) for row in rows]
    
    def actualizar(self, usuario: Usuario) -> Usuario:
        """Actualiza un usuario existente"""
        if not usuario.id:
            raise ValueError("El usuario debe tener un ID para actualizar")
        
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE usuarios
                SET nombre = ?, email = ?, password_hash = ?
                WHERE id = ?
            ''', (usuario.nombre, usuario.email, usuario.password_hash, usuario.id))
            
            if cursor.rowcount == 0:
                raise EntityNotFoundException(f"Usuario {usuario.id} no encontrado")
            
            return usuario
    
    def eliminar(self, usuario_id: int) -> bool:
        """Elimina un usuario"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM usuarios WHERE id = ?', (usuario_id,))
            return cursor.rowcount > 0
