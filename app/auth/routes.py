from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from werkzeug.urls import url_parse
from app.auth import bp
from app import db
from app.models import User


@bp.route('/login', methods=['GET', 'POST'])
def login():
    """Ruta de inicio de sesión."""
    # Si el usuario ya está autenticado, redirigir al dashboard
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Buscar usuario en la base de datos
        user = User.query.filter_by(username=username).first()
        
        # Verificar si existe el usuario y si la contraseña es correcta
        if user is None or not user.check_password(password):
            flash('Usuario o contraseña incorrectos', 'danger')
            return redirect(url_for('auth.login'))
        
        # Iniciar sesión del usuario
        login_user(user, remember=True)
        flash(f'¡Bienvenido de nuevo, {user.username}!', 'success')
        
        # Redirigir a la página que intentaba acceder o al dashboard
        next_page = request.args.get('next')
        if not next_page or url_parse(next_page).netloc != '':
            next_page = url_for('index')
        return redirect(next_page)
    
    # Mostrar formulario de login (GET)
    return render_template('auth/login.html')


@bp.route('/register', methods=['GET', 'POST'])
def register():
    """Ruta de registro de nuevo usuario."""
    # Si el usuario ya está autenticado, redirigir al dashboard
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        password_confirm = request.form.get('password_confirm')
        
        # Validaciones
        if not username or not email or not password:
            flash('Todos los campos son obligatorios', 'danger')
            return redirect(url_for('auth.register'))
        
        if password != password_confirm:
            flash('Las contraseñas no coinciden', 'danger')
            return redirect(url_for('auth.register'))
        
        if len(password) < 6:
            flash('La contraseña debe tener al menos 6 caracteres', 'warning')
            return redirect(url_for('auth.register'))
        
        # Verificar si el usuario ya existe
        if User.query.filter_by(username=username).first():
            flash('El nombre de usuario ya está en uso', 'danger')
            return redirect(url_for('auth.register'))
        
        if User.query.filter_by(email=email).first():
            flash('El correo electrónico ya está registrado', 'danger')
            return redirect(url_for('auth.register'))
        
        # Crear nuevo usuario
        user = User(username=username, email=email)
        user.set_password(password)
        
        try:
            db.session.add(user)
            db.session.commit()
            flash(f'¡Cuenta creada exitosamente! Bienvenido, {username}', 'success')
            
            # Iniciar sesión automáticamente después del registro
            login_user(user)
            return redirect(url_for('index'))
        except Exception as e:
            db.session.rollback()
            flash('Error al crear la cuenta. Intenta nuevamente.', 'danger')
            return redirect(url_for('auth.register'))
    
    # Mostrar formulario de registro (GET)
    return render_template('auth/register.html')


@bp.route('/logout')
def logout():
    """Ruta para cerrar sesión."""
    logout_user()
    flash('Has cerrado sesión correctamente', 'info')
    return redirect(url_for('index'))