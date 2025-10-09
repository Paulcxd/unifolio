import os
from flask import Flask, render_template
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy 
from app import models # Importación clave para que SQLAlchemy conozca los modelos

load_dotenv()

# Inicialización ÚNICA del objeto de base de datos
db = SQLAlchemy() 

def create_app(config_object=None):
    app = Flask(__name__)

    # 1. Configuración
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY') or 'super_secreto_dev',
        # Configuración de la DB
        SQLALCHEMY_DATABASE_URI=os.environ.get('DATABASE_URL'),
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )
    
    # 2. Inicialización de extensiones
    db.init_app(app) 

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
    
    # Aseguramos que las tablas se creen antes de iniciar el servidor.
    with app.app_context():
        # db.create_all() usa la importación de 'app.models' de arriba
        db.create_all() 
    
    # Ejecutar en host='0.0.0.0' para permitir conexiones desde tu PC
    app.run(debug=True, host='0.0.0.0', port=5003)