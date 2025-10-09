# app/auth/routes.py
from flask import render_template, request, url_for, flash, redirect
from app.auth import bp # Importamos el Blueprint

# Ruta del formulario de Login (accesible en /auth/login)
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 1. Obtener datos del formulario
        username = request.form.get('username')
        password = request.form.get('password')
        
        # 2. Lógica de verificación (por ahora, una simple comprobación)
        if username == 'admin' and password == '1234':
            # En una app real, usarías flask_login aquí
            flash('¡Inicio de sesión exitoso!', 'success')
            return redirect(url_for('index')) # Redirigir al dashboard (index)
        else:
            flash('Usuario o contraseña incorrectos.', 'danger')

    # Para el método GET, mostrar el formulario de login
    return render_template('auth/login.html', title='Iniciar Sesión')

# Ruta de Logout (por ahora, solo muestra un mensaje)
@bp.route('/logout')
def logout():
    flash('Has cerrado la sesión.', 'info')
    return redirect(url_for('index'))