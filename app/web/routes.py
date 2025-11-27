# Definición de rutas → controlador/acción
from flask import Flask
from app.web.controllers.auth_controller import auth_bp
from app.web.controllers.dashboard_controller import dashboard_bp
from app.web.controllers.cuenta_controller import cuenta_bp
from app.web.controllers.transaccion_controller import transaccion_bp
from app.web.controllers.presupuesto_controller import presupuesto_bp
from app.web.controllers.reporte_controller import reporte_bp
from app.web.controllers.export_controller import export_bp


def register_routes(app: Flask):
    """Registra todas las rutas de la aplicación (SRP)"""
    # Registrar blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(cuenta_bp)
    app.register_blueprint(transaccion_bp)
    app.register_blueprint(presupuesto_bp)
    app.register_blueprint(reporte_bp)
    app.register_blueprint(export_bp)  # Nuevo: Exportación a Excel
    
    # Ruta raíz redirige al dashboard
    @app.route('/')
    def index():
        from flask import redirect, url_for
        return redirect(url_for('dashboard.index'))
