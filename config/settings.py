# Configuración general de la aplicación
import os
from datetime import timedelta


class Settings:
    """Configuración de la aplicación (SRP, KISS)"""
    
    # Configuración de la aplicación
    APP_NAME = "Finance Track"
    VERSION = "1.0.0"
    DEBUG = True
    
    # Configuración de seguridad
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    SESSION_LIFETIME = timedelta(hours=24)
    
    # Configuración de base de datos
    DATABASE_PATH = os.environ.get('DATABASE_PATH', None)
    
    # Configuración de monedas soportadas
    SUPPORTED_CURRENCIES = ['USD', 'EUR', 'MXN', 'ARS', 'COP']
    DEFAULT_CURRENCY = 'USD'
    
    # Tipos de cuenta
    ACCOUNT_TYPES = ['Efectivo', 'Banco', 'Tarjeta de Crédito', 'Inversión', 'Ahorro']
    
    # Tipos de transacción
    TRANSACTION_TYPES = ['Ingreso', 'Gasto', 'Transferencia']
    
    # Tipos de categoría
    CATEGORY_TYPES = ['Ingreso', 'Gasto']
    
    # Periodos de presupuesto
    BUDGET_PERIODS = ['Semanal', 'Mensual', 'Trimestral', 'Anual']
    
    # Configuración de paginación
    ITEMS_PER_PAGE = 20
    
    # Colores predefinidos para categorías
    CATEGORY_COLORS = [
        '#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8',
        '#F7DC6F', '#BB8FCE', '#85C1E2', '#F8B739', '#52B788'
    ]


# Instancia global de configuración
settings = Settings()
