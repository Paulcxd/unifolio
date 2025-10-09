# unifolio.py (Actualizado)

import os
from flask import Flask, render_template
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy # <--- NUEVA IMPORTACIÓN

load_dotenv()

# Inicializamos el objeto de base de datos *fuera* de la función
db = SQLAlchemy() # <--- INICIALIZACIÓN DE LA DB

def create_app(config_object=None):
    app = Flask(__name__)

    # 1. Configuración
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY') or 'super_secreto_dev',
        # Configuración de la DB
        SQLALCHEMY_DATABASE_URI=os.environ.get('DATABASE_URL'), # <--- NUEVA LÍNEA
        SQLALCHEMY_TRACK_MODIFICATIONS=False # Recomendado para silencio de warning
    )
    
    # 2. Inicialización de extensiones
    db.init_app(app) # <--- INICIALIZACIÓN DENTRO DEL CONTEXTO DE LA APP

    # 3. Registro de Blueprints (Módulos)
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    # 4. Rutas principales
    @app.route('/')
    def index():
        return render_template('index.html', title='Dashboard')

    return app

if __name__ == '__main__':
    app = create_app()
    # Para la primera vez, puedes crear las tablas aquí:
    with app.app_context():
        db.create_all()
    
    app.run(debug=True, port=5003)