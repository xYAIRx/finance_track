# Controlador de presupuestos (SRP, DRY, KISS)
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app.infrastructure.persistence.categoria_repo_sql import CategoriaRepositorySQL
from app.infrastructure.persistence.transaccion_repo_sql import TransaccionRepositorySQL
from app.domain.services.presupuesto_service import PresupuestoService
from config.database import db_config
from config.settings import settings
from app.web.controllers.dashboard_controller import login_required

presupuesto_bp = Blueprint('presupuesto', __name__, url_prefix='/presupuestos')

categoria_repo = CategoriaRepositorySQL(db_config)
transaccion_repo = TransaccionRepositorySQL(db_config)
presupuesto_service = PresupuestoService(transaccion_repo)


@presupuesto_bp.route('/')
@login_required
def index():
    """Lista de presupuestos del usuario"""
    usuario_id = session['usuario_id']
    categorias = categoria_repo.obtener_por_tipo(usuario_id, 'Gasto')
    
    return render_template('presupuestos/index.html', 
                         categorias=categorias,
                         periodos=settings.BUDGET_PERIODS)
