# App module
from flask import Flask
from config.settings import settings
from config.database import db_config


def create_app():
    """Factory para crear la aplicación Flask (SRP, DIP)"""
    app = Flask(__name__, 
                template_folder='web/views',
                static_folder='../static')
    
    # Configuración
    app.config['SECRET_KEY'] = settings.SECRET_KEY
    app.config['DEBUG'] = settings.DEBUG
    
    # Inicializar base de datos
    db_config.initialize_database()
    
    # Registrar rutas
    from app.web.routes import register_routes
    register_routes(app)
    
    return app
