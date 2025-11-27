# Implementación SQL del repositorio de Cuenta
# Implementa ICuentaRepository
from typing import List, Optional
from datetime import datetime
from app.domain.models.cuenta import Cuenta
from app.domain.repositories.i_cuenta_repo import ICuentaRepository
from app.domain.exceptions import EntityNotFoundException
from config.database import DatabaseConfig


class CuentaRepositorySQL(ICuentaRepository):
    """Implementación SQL del repositorio de Cuenta (LSP, DIP)"""
    
    def __init__(self, db_config: DatabaseConfig):
        self.db_config = db_config
    
    def crear(self, cuenta: Cuenta) -> Cuenta:
        """Crea una nueva cuenta"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO cuentas (usuario_id, nombre, tipo, saldo, moneda)
                VALUES (?, ?, ?, ?, ?)
            ''', (cuenta.usuario_id, cuenta.nombre, cuenta.tipo, cuenta.saldo, cuenta.moneda))
            
            cuenta.id = cursor.lastrowid
            cuenta.fecha_creacion = datetime.now()
            return cuenta
    
    def obtener_por_id(self, cuenta_id: int) -> Optional[Cuenta]:
        """Obtiene una cuenta por su ID"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM cuentas WHERE id = ?', (cuenta_id,))
            row = cursor.fetchone()
            
            if row:
                return Cuenta.from_dict(dict(row))
            return None
    
    def obtener_por_usuario(self, usuario_id: int) -> List[Cuenta]:
        """Obtiene todas las cuentas de un usuario"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM cuentas WHERE usuario_id = ?', (usuario_id,))
            rows = cursor.fetchall()
            
            return [Cuenta.from_dict(dict(row)) for row in rows]
    
    def actualizar(self, cuenta: Cuenta) -> Cuenta:
        """Actualiza una cuenta existente"""
        if not cuenta.id:
            raise ValueError("La cuenta debe tener un ID para actualizar")
        
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE cuentas
                SET nombre = ?, tipo = ?, saldo = ?, moneda = ?
                WHERE id = ?
            ''', (cuenta.nombre, cuenta.tipo, cuenta.saldo, cuenta.moneda, cuenta.id))
            
            if cursor.rowcount == 0:
                raise EntityNotFoundException(f"Cuenta {cuenta.id} no encontrada")
            
            return cuenta
    
    def eliminar(self, cuenta_id: int) -> bool:
        """Elimina una cuenta"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM cuentas WHERE id = ?', (cuenta_id,))
            return cursor.rowcount > 0
    
    def actualizar_saldo(self, cuenta_id: int, monto: float) -> bool:
        """Actualiza el saldo de una cuenta"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE cuentas
                SET saldo = saldo + ?
                WHERE id = ?
            ''', (monto, cuenta_id))
            
            return cursor.rowcount > 0
