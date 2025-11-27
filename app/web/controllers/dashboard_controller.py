# Controlador del dashboard (SRP, DRY, KISS)
from flask import Blueprint, render_template, session, redirect, url_for
from app.infrastructure.persistence.cuenta_repo_sql import CuentaRepositorySQL
from app.infrastructure.persistence.transaccion_repo_sql import TransaccionRepositorySQL
from app.infrastructure.persistence.categoria_repo_sql import CategoriaRepositorySQL
from app.domain.services.reporte_service import ReporteService
from config.database import db_config
from functools import wraps

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

# Repositorios
cuenta_repo = CuentaRepositorySQL(db_config)
transaccion_repo = TransaccionRepositorySQL(db_config)
categoria_repo = CategoriaRepositorySQL(db_config)

# Servicios
reporte_service = ReporteService(transaccion_repo, cuenta_repo, categoria_repo)


def login_required(f):
    """Decorador para requerir autenticación"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


@dashboard_bp.route('/')
@login_required
def index():
    """Página principal del dashboard"""
    usuario_id = session['usuario_id']
    
    # Obtener datos para el dashboard
    cuentas = cuenta_repo.obtener_por_usuario(usuario_id)
    patrimonio = reporte_service.calcular_patrimonio_neto(usuario_id)
    resumen_mensual = reporte_service.calcular_resumen_mensual(usuario_id)
    gastos_por_categoria = reporte_service.calcular_gastos_por_categoria(usuario_id)
    
    # Obtener últimas transacciones de todas las cuentas
    ultimas_transacciones = []
    for cuenta in cuentas[:3]:  # Primeras 3 cuentas
        trans = transaccion_repo.obtener_por_cuenta(cuenta.id, limite=5)
        ultimas_transacciones.extend(trans)
    
    # Ordenar por fecha
    ultimas_transacciones.sort(key=lambda x: x.fecha, reverse=True)
    ultimas_transacciones = ultimas_transacciones[:10]
    
    return render_template('dashboard/index.html',
                         cuentas=cuentas,
                         patrimonio=patrimonio,
                         resumen_mensual=resumen_mensual,
                         gastos_por_categoria=gastos_por_categoria,
                         ultimas_transacciones=ultimas_transacciones)
