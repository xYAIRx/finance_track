# Controlador de transacciones (SRP, DRY, KISS)
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app.infrastructure.persistence.cuenta_repo_sql import CuentaRepositorySQL
from app.infrastructure.persistence.transaccion_repo_sql import TransaccionRepositorySQL
from app.infrastructure.persistence.categoria_repo_sql import CategoriaRepositorySQL
from app.domain.services.transaccion_service import TransaccionService
from config.database import db_config
from app.web.controllers.dashboard_controller import login_required

transaccion_bp = Blueprint('transaccion', __name__, url_prefix='/transacciones')

# Repositorios
cuenta_repo = CuentaRepositorySQL(db_config)
transaccion_repo = TransaccionRepositorySQL(db_config)
categoria_repo = CategoriaRepositorySQL(db_config)

# Servicios
transaccion_service = TransaccionService(transaccion_repo, cuenta_repo)


@transaccion_bp.route('/')
@login_required
def index():
    """Lista de transacciones del usuario"""
    usuario_id = session['usuario_id']
    cuentas = cuenta_repo.obtener_por_usuario(usuario_id)
    
    # Obtener transacciones de todas las cuentas
    todas_transacciones = []
    for cuenta in cuentas:
        trans = transaccion_repo.obtener_por_cuenta(cuenta.id, limite=50)
        todas_transacciones.extend(trans)
    
    # Ordenar por fecha
    todas_transacciones.sort(key=lambda x: x.fecha, reverse=True)
    
    return render_template('transacciones/index.html', 
                         transacciones=todas_transacciones,
                         cuentas=cuentas)


@transaccion_bp.route('/nueva', methods=['GET', 'POST'])
@login_required
def nueva():
    """Crear nueva transacción"""
    usuario_id = session['usuario_id']
    cuentas = cuenta_repo.obtener_por_usuario(usuario_id)
    categorias = categoria_repo.obtener_por_usuario(usuario_id)
    
    if request.method == 'POST':
        try:
            tipo = request.form.get('tipo')
            cuenta_id = int(request.form.get('cuenta_id'))
            monto = float(request.form.get('monto'))
            categoria_id = request.form.get('categoria_id')
            categoria_id = int(categoria_id) if categoria_id else None
            descripcion = request.form.get('descripcion')
            
            if tipo == 'Ingreso':
                transaccion_service.registrar_ingreso(cuenta_id, monto, categoria_id, descripcion)
                flash('Ingreso registrado exitosamente', 'success')
            elif tipo == 'Gasto':
                transaccion_service.registrar_gasto(cuenta_id, monto, categoria_id, descripcion)
                flash('Gasto registrado exitosamente', 'success')
            elif tipo == 'Transferencia':
                cuenta_destino_id = int(request.form.get('cuenta_destino_id'))
                transaccion_service.registrar_transferencia(cuenta_id, cuenta_destino_id, monto, descripcion)
                flash('Transferencia registrada exitosamente', 'success')
            
            return redirect(url_for('transaccion.index'))
        except Exception as e:
            flash(f'Error al crear transacción: {str(e)}', 'error')
    
    return render_template('transacciones/nueva.html', 
                         cuentas=cuentas,
                         categorias=categorias)


@transaccion_bp.route('/<int:transaccion_id>/eliminar', methods=['POST'])
@login_required
def eliminar(transaccion_id):
    """Eliminar transacción"""
    transaccion = transaccion_repo.obtener_por_id(transaccion_id)
    
    if transaccion:
        # Verificar que la cuenta pertenece al usuario
        cuenta = cuenta_repo.obtener_por_id(transaccion.cuenta_id)
        if cuenta and cuenta.usuario_id == session['usuario_id']:
            # Revertir el efecto en el saldo
            if transaccion.es_ingreso():
                cuenta_repo.actualizar_saldo(transaccion.cuenta_id, -transaccion.monto)
            elif transaccion.es_gasto():
                cuenta_repo.actualizar_saldo(transaccion.cuenta_id, transaccion.monto)
            
            transaccion_repo.eliminar(transaccion_id)
            flash('Transacción eliminada exitosamente', 'success')
        else:
            flash('No tienes permiso para eliminar esta transacción', 'error')
    else:
        flash('Transacción no encontrada', 'error')
    
    return redirect(url_for('transaccion.index'))
