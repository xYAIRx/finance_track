# Controlador de cuentas (SRP, DRY, KISS)
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app.infrastructure.persistence.cuenta_repo_sql import CuentaRepositorySQL
from app.domain.models.cuenta import Cuenta
from config.database import db_config
from config.settings import settings
from app.web.controllers.dashboard_controller import login_required

cuenta_bp = Blueprint('cuenta', __name__, url_prefix='/cuentas')
cuenta_repo = CuentaRepositorySQL(db_config)


@cuenta_bp.route('/')
@login_required
def index():
    """Lista de cuentas del usuario"""
    usuario_id = session['usuario_id']
    cuentas = cuenta_repo.obtener_por_usuario(usuario_id)
    return render_template('cuentas/index.html', cuentas=cuentas)


@cuenta_bp.route('/nueva', methods=['GET', 'POST'])
@login_required
def nueva():
    """Crear nueva cuenta"""
    if request.method == 'POST':
        try:
            cuenta = Cuenta(
                id=None,
                usuario_id=session['usuario_id'],
                nombre=request.form.get('nombre'),
                tipo=request.form.get('tipo'),
                saldo=float(request.form.get('saldo', 0)),
                moneda=request.form.get('moneda', 'USD')
            )
            
            cuenta_repo.crear(cuenta)
            flash('Cuenta creada exitosamente', 'success')
            return redirect(url_for('cuenta.index'))
        except Exception as e:
            flash(f'Error al crear cuenta: {str(e)}', 'error')
    
    return render_template('cuentas/nueva.html', 
                         tipos_cuenta=settings.ACCOUNT_TYPES,
                         monedas=settings.SUPPORTED_CURRENCIES)


@cuenta_bp.route('/<int:cuenta_id>/editar', methods=['GET', 'POST'])
@login_required
def editar(cuenta_id):
    """Editar cuenta existente"""
    cuenta = cuenta_repo.obtener_por_id(cuenta_id)
    
    if not cuenta or cuenta.usuario_id != session['usuario_id']:
        flash('Cuenta no encontrada', 'error')
        return redirect(url_for('cuenta.index'))
    
    if request.method == 'POST':
        try:
            cuenta.nombre = request.form.get('nombre')
            cuenta.tipo = request.form.get('tipo')
            cuenta.moneda = request.form.get('moneda')
            
            cuenta_repo.actualizar(cuenta)
            flash('Cuenta actualizada exitosamente', 'success')
            return redirect(url_for('cuenta.index'))
        except Exception as e:
            flash(f'Error al actualizar cuenta: {str(e)}', 'error')
    
    return render_template('cuentas/editar.html', 
                         cuenta=cuenta,
                         tipos_cuenta=settings.ACCOUNT_TYPES,
                         monedas=settings.SUPPORTED_CURRENCIES)


@cuenta_bp.route('/<int:cuenta_id>/eliminar', methods=['POST'])
@login_required
def eliminar(cuenta_id):
    """Eliminar cuenta"""
    cuenta = cuenta_repo.obtener_por_id(cuenta_id)
    
    if cuenta and cuenta.usuario_id == session['usuario_id']:
        cuenta_repo.eliminar(cuenta_id)
        flash('Cuenta eliminada exitosamente', 'success')
    else:
        flash('Cuenta no encontrada', 'error')
    
    return redirect(url_for('cuenta.index'))
