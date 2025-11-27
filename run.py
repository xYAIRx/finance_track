# Punto de entrada de la aplicación
# Registra rutas, DI, etc.
from app import create_app
from config.settings import settings

if __name__ == '__main__':
    print(f"=== {settings.APP_NAME} v{settings.VERSION} ===")
    print("Iniciando aplicación...")
    
    app = create_app()
    
    print(f"Servidor corriendo en http://localhost:5000")
    print("Presiona Ctrl+C para detener")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=settings.DEBUG
    )
