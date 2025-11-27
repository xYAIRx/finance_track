# Configuración de conexión a la base de datos
import sqlite3
from contextlib import contextmanager
from typing import Generator
import os

# Configuración de base de datos con patrón Singleton
import sqlite3
from contextlib import contextmanager
from datetime import datetime
import threading


class DatabaseConfig:
    """
    Configuración de base de datos usando patrón Singleton (GoF)
    Garantiza una única instancia de configuración en toda la aplicación
    Thread-safe para entornos concurrentes
    """
    _instance = None
    _lock = threading.Lock()
    _initialized = False
    
    def __new__(cls, db_path: str = 'finance_track.db'):
        """
        Implementación del patrón Singleton
        Usa double-checked locking para thread-safety
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(DatabaseConfig, cls).__new__(cls)
        return cls._instance
    
    def __init__(self, db_path: str = 'finance_track.db'):
        """
        Inicializa la configuración solo una vez
        """
        if not DatabaseConfig._initialized:
            with DatabaseConfig._lock:
                if not DatabaseConfig._initialized:
                    self.db_path = db_path
                    DatabaseConfig._initialized = True
    
    @contextmanager
    def get_connection(self):
        """Context manager para manejar conexiones a la base de datos"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def initialize_database(self):
        """Crea las tablas de la base de datos si no existen"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Tabla de usuarios
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Tabla de cuentas
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS cuentas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    nombre TEXT NOT NULL,
                    tipo TEXT NOT NULL,
                    saldo REAL DEFAULT 0,
                    moneda TEXT DEFAULT 'USD',
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                )
            ''')
            
            # Tabla de categorías
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS categorias (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    nombre TEXT NOT NULL,
                    tipo TEXT NOT NULL,
                    color TEXT,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                )
            ''')
            
            # Tabla de transacciones
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transacciones (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cuenta_id INTEGER NOT NULL,
                    categoria_id INTEGER,
                    tipo TEXT NOT NULL,
                    monto REAL NOT NULL,
                    descripcion TEXT,
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (cuenta_id) REFERENCES cuentas(id) ON DELETE CASCADE,
                    FOREIGN KEY (categoria_id) REFERENCES categorias(id) ON DELETE SET NULL
                )
            ''')
            
            # Tabla de presupuestos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS presupuestos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    categoria_id INTEGER NOT NULL,
                    monto_limite REAL NOT NULL,
                    periodo TEXT NOT NULL,
                    fecha_inicio DATE NOT NULL,
                    fecha_fin DATE NOT NULL,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
                    FOREIGN KEY (categoria_id) REFERENCES categorias(id) ON DELETE CASCADE
                )
            ''')
            
            # Tabla de metas de ahorro
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS metas_ahorro (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    nombre TEXT NOT NULL,
                    monto_objetivo REAL NOT NULL,
                    monto_actual REAL DEFAULT 0,
                    fecha_objetivo DATE,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                )
            ''')


# Instancia global Singleton
db_config = DatabaseConfig()
