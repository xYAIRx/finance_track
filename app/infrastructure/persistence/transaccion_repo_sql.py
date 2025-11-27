# Implementación SQL del repositorio de Transacción
# Implementa ITransaccionRepository
from typing import List, Optional
from datetime import date, datetime
from app.domain.models.transaccion import Transaccion
from app.domain.repositories.i_transaccion_repo import ITransaccionRepository
from app.domain.exceptions import EntityNotFoundException
from config.database import DatabaseConfig


class TransaccionRepositorySQL(ITransaccionRepository):
    """Implementación SQL del repositorio de Transacción (LSP, DIP)"""
    
    def __init__(self, db_config: DatabaseConfig):
        self.db_config = db_config
    
    def crear(self, transaccion: Transaccion) -> Transaccion:
        """Crea una nueva transacción"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO transacciones (cuenta_id, categoria_id, tipo, monto, descripcion, fecha)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (transaccion.cuenta_id, transaccion.categoria_id, transaccion.tipo, 
                  transaccion.monto, transaccion.descripcion, transaccion.fecha))
            
            transaccion.id = cursor.lastrowid
            return transaccion
    
    def obtener_por_id(self, transaccion_id: int) -> Optional[Transaccion]:
        """Obtiene una transacción por su ID"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM transacciones WHERE id = ?', (transaccion_id,))
            row = cursor.fetchone()
            
            if row:
                return Transaccion.from_dict(dict(row))
            return None
    
    def obtener_por_cuenta(self, cuenta_id: int, limite: int = 100) -> List[Transaccion]:
        """Obtiene transacciones de una cuenta"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM transacciones 
                WHERE cuenta_id = ? 
                ORDER BY fecha DESC 
                LIMIT ?
            ''', (cuenta_id, limite))
            rows = cursor.fetchall()
            
            return [Transaccion.from_dict(dict(row)) for row in rows]
    
    def obtener_por_categoria(self, categoria_id: int, fecha_inicio: date = None, fecha_fin: date = None) -> List[Transaccion]:
        """Obtiene transacciones de una categoría en un rango de fechas"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            
            if fecha_inicio and fecha_fin:
                cursor.execute('''
                    SELECT * FROM transacciones 
                    WHERE categoria_id = ? AND fecha BETWEEN ? AND ?
                    ORDER BY fecha DESC
                ''', (categoria_id, fecha_inicio, fecha_fin))
            else:
                cursor.execute('''
                    SELECT * FROM transacciones 
                    WHERE categoria_id = ?
                    ORDER BY fecha DESC
                ''', (categoria_id,))
            
            rows = cursor.fetchall()
            return [Transaccion.from_dict(dict(row)) for row in rows]
    
    def obtener_por_rango_fechas(self, cuenta_id: int, fecha_inicio: date, fecha_fin: date) -> List[Transaccion]:
        """Obtiene transacciones en un rango de fechas"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM transacciones 
                WHERE cuenta_id = ? AND fecha BETWEEN ? AND ?
                ORDER BY fecha DESC
            ''', (cuenta_id, fecha_inicio, fecha_fin))
            rows = cursor.fetchall()
            
            return [Transaccion.from_dict(dict(row)) for row in rows]
    
    def actualizar(self, transaccion: Transaccion) -> Transaccion:
        """Actualiza una transacción existente"""
        if not transaccion.id:
            raise ValueError("La transacción debe tener un ID para actualizar")
        
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE transacciones
                SET categoria_id = ?, tipo = ?, monto = ?, descripcion = ?, fecha = ?
                WHERE id = ?
            ''', (transaccion.categoria_id, transaccion.tipo, transaccion.monto, 
                  transaccion.descripcion, transaccion.fecha, transaccion.id))
            
            if cursor.rowcount == 0:
                raise EntityNotFoundException(f"Transacción {transaccion.id} no encontrada")
            
            return transaccion
    
    def eliminar(self, transaccion_id: int) -> bool:
        """Elimina una transacción"""
        with self.db_config.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM transacciones WHERE id = ?', (transaccion_id,))
            return cursor.rowcount > 0
