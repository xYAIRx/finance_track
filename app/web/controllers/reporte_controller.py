# Controlador de reportes (SRP, DRY, KISS)
from flask import Blueprint, render_template, request, session
from app.infrastructure.persistence.cuenta_repo_sql import CuentaRepositorySQL
from app.infrastructure.persistence.transaccion_repo_sql import TransaccionRepositorySQL
from app.infrastructure.persistence.categoria_repo_sql import CategoriaRepositorySQL
from app.domain.services.reporte_service import ReporteService
from config.database import db_config
from app.web.controllers.dashboard_controller import login_required
from datetime import date, timedelta

reporte_bp = Blueprint('reporte', __name__, url_prefix='/reportes')

# Repositorios
cuenta_repo = CuentaRepositorySQL(db_config)
transaccion_repo = TransaccionRepositorySQL(db_config)
categoria_repo = CategoriaRepositorySQL(db_config)

# Servicios
reporte_service = ReporteService(transaccion_repo, cuenta_repo, categoria_repo)


@reporte_bp.route('/')
@login_required
def index():
    """Página principal de reportes"""
    usuario_id = session['usuario_id']
    
    # Obtener parámetros de fecha
    fecha_fin = date.today()
    fecha_inicio = fecha_fin - timedelta(days=30)
    
    # Generar reportes
    resumen_mensual = reporte_service.calcular_resumen_mensual(usuario_id)
    gastos_por_categoria = reporte_service.calcular_gastos_por_categoria(usuario_id, fecha_inicio, fecha_fin)
    patrimonio = reporte_service.calcular_patrimonio_neto(usuario_id)
    
    return render_template('reportes/index.html',
                         resumen_mensual=resumen_mensual,
                         gastos_por_categoria=gastos_por_categoria,
                         patrimonio=patrimonio,
                         fecha_inicio=fecha_inicio,
                         fecha_fin=fecha_fin)
