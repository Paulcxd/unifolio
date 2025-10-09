# app/auth/routes.py
from flask import render_template, request, url_for, flash, redirect
from app.auth import bp 
from unifolio import db # Importar el objeto db
from app.models import User # Importar el modelo User

# Ruta del formulario de Login (accesible en /auth/login)
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # 1. Buscar usuario por nombre
        user = db.session.execute(db.select(User).filter_by(username=username)).scalar_one_or_none()
        
        # 2. Verificar existencia y contraseña
        if user is None or not user.check_password(password):
            flash('Usuario o contraseña incorrectos.', 'danger')
        else:
            # Lógica de inicio de sesión exitoso (usar flask_login luego)
            flash(f'¡Bienvenido, {user.username}!', 'success')
            return redirect(url_for('index'))

    return render_template('auth/login.html', title='Iniciar Sesión')

# Ruta de Logout (por ahora, solo muestra un mensaje)
@bp.route('/logout')
def logout():
    flash('Has cerrado la sesión.', 'info')
    return redirect(url_for('index'))