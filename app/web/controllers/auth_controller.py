# Controlador de autenticación (SRP, DRY, KISS)
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app.infrastructure.persistence.usuario_repo_sql import UsuarioRepositorySQL
from app.infrastructure.auth.password_hasher_bcrypt import PasswordHasher
from app.domain.models.usuario import Usuario
from config.database import db_config

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
usuario_repo = UsuarioRepositorySQL(db_config)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Página de inicio de sesión"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Buscar usuario
        usuario = usuario_repo.obtener_por_email(email)
        
        if usuario and PasswordHasher.verify_password(password, usuario.password_hash):
            # Iniciar sesión
            session['usuario_id'] = usuario.id
            session['usuario_nombre'] = usuario.nombre
            flash('Inicio de sesión exitoso', 'success')
            return redirect(url_for('dashboard.index'))
        else:
            flash('Email o contraseña incorrectos', 'error')
    
    return render_template('auth/login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Página de registro"""
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        password = request.form.get('password')
        
        try:
            # Crear usuario
            password_hash = PasswordHasher.hash_password(password)
            usuario = Usuario(
                id=None,
                nombre=nombre,
                email=email,
                password_hash=password_hash
            )
            
            usuario_creado = usuario_repo.crear(usuario)
            flash('Registro exitoso. Por favor inicia sesión.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            flash(f'Error al registrar: {str(e)}', 'error')
    
    return render_template('auth/register.html')


@auth_bp.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    flash('Sesión cerrada', 'info')
    return redirect(url_for('auth.login'))
