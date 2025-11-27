# Controlador de exportación a Excel con Decorator Pattern
import os
from flask import Blueprint, send_file, session, flash, redirect, url_for
from app.infrastructure.factories.repository_factory import RepositoryFactory
from app.domain.services.reporte_service import ReporteService
from app.domain.services.excel_export_service import ExcelExportService
from app.domain.decorators.validation_export_decorator import ValidationExportDecorator
from app.domain.decorators.logging_export_decorator import LoggingExportDecorator
from app.domain.decorators.compression_export_decorator import CompressionExportDecorator
from app.web.controllers.dashboard_controller import login_required
from datetime import date, timedelta

export_bp = Blueprint('export', __name__, url_prefix='/export')

# Repositorios usando Factory Pattern
repo_factory = RepositoryFactory()
cuenta_repo = repo_factory.create_cuenta_repository()
transaccion_repo = repo_factory.create_transaccion_repository()
categoria_repo = repo_factory.create_categoria_repository()

# Servicios
reporte_service = ReporteService(transaccion_repo, cuenta_repo, categoria_repo)

# Servicio de exportación con Decorator Pattern (cadena de decoradores)
base_excel_service = ExcelExportService()
validated_service = ValidationExportDecorator(base_excel_service)
logged_service = LoggingExportDecorator(validated_service)
# Opcional: agregar compresión
# excel_service = CompressionExportDecorator(logged_service, compress=False)
excel_service = logged_service  # Sin compresión por defecto


@export_bp.route('/transacciones')
@login_required
def export_transacciones():
    """Exporta todas las transacciones del usuario a Excel"""
    usuario_id = session['usuario_id']
    
    # Obtener todas las transacciones
    cuentas = cuenta_repo.obtener_por_usuario(usuario_id)
    todas_transacciones = []
    
    for cuenta in cuentas:
        trans = transaccion_repo.obtener_por_cuenta(cuenta.id, limite=1000)
        todas_transacciones.extend(trans)
    
    # Ordenar por fecha
    todas_transacciones.sort(key=lambda x: x.fecha, reverse=True)
    
    # Exportar
    try:
        filepath = excel_service.export_transactions(todas_transacciones)
        if not os.path.exists(filepath):
            flash(f'Error: archivo no encontrado', 'error')
            return redirect(url_for('transaccion.index'))
        
        return send_file(
            filepath,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name='transacciones.xlsx'
        )
    except Exception as e:
        flash(f'Error al exportar: {str(e)}', 'error')
        return redirect(url_for('transaccion.index'))


@export_bp.route('/reporte-mensual')
@login_required
def export_reporte_mensual():
    """Exporta el reporte mensual a Excel"""
    usuario_id = session['usuario_id']
    
    try:
        # Generar reporte
        reporte = reporte_service.calcular_resumen_mensual(usuario_id)
        
        # Exportar
        filepath = excel_service.export_monthly_report(reporte)
        if not os.path.exists(filepath):
            flash(f'Error: archivo no encontrado', 'error')
            return redirect(url_for('reporte.index'))
        
        return send_file(
            filepath,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name='reporte_mensual.xlsx'
        )
    except Exception as e:
        flash(f'Error al exportar: {str(e)}', 'error')
        return redirect(url_for('reporte.index'))


@export_bp.route('/reporte-categorias')
@login_required
def export_reporte_categorias():
    """Exporta el reporte por categorías a Excel"""
    usuario_id = session['usuario_id']
    
    try:
        # Generar reporte
        fecha_fin = date.today()
        fecha_inicio = fecha_fin - timedelta(days=30)
        categorias = reporte_service.calcular_gastos_por_categoria(usuario_id, fecha_inicio, fecha_fin)
        
        # Exportar
        filepath = excel_service.export_category_report(categorias)
        if not os.path.exists(filepath):
            flash(f'Error: archivo no encontrado', 'error')
            return redirect(url_for('reporte.index'))
        
        return send_file(
            filepath,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name='reporte_categorias.xlsx'
        )
    except Exception as e:
        flash(f'Error al exportar: {str(e)}', 'error')
        return redirect(url_for('reporte.index'))


@export_bp.route('/reporte-cuentas')
@login_required
def export_reporte_cuentas():
    """Exporta el reporte de cuentas a Excel"""
    usuario_id = session['usuario_id']
    
    try:
        # Obtener cuentas
        cuentas = cuenta_repo.obtener_por_usuario(usuario_id)
        
        # Exportar
        filepath = excel_service.export_accounts_report(cuentas)
        
        # Verificar que el archivo existe
        if not os.path.exists(filepath):
            flash(f'Error: archivo no encontrado en {filepath}', 'error')
            return redirect(url_for('cuenta.index'))
        
        flash('Reporte de cuentas exportado exitosamente', 'success')
        return send_file(
            filepath,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name='reporte_cuentas.xlsx'
        )
    except Exception as e:
        flash(f'Error al exportar: {str(e)}', 'error')
        return redirect(url_for('cuenta.index'))
