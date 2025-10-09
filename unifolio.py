import os
from flask import Flask, render_template
from dotenv import load_dotenv
# flask_sqlalchemy ya no se importa aquí

load_dotenv()

# Ya no se inicializa 'db' aquí. 'db' se importará desde app/__init__.py

def create_app(config_object=None):
    # 1. Creación e inicialización de la aplicación Flask
    # CORRECCIÓN: Indicamos explícitamente la ruta de las plantillas.
    app = Flask(__name__, template_folder='app/templates')

    # 2. Configuración
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY') or 'super_secreto_dev',
        # Configuración de la DB
        SQLALCHEMY_DATABASE_URI=os.environ.get('DATABASE_URL'),
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )
    
    # 3. Inicialización de extensiones (DB)
    # Importamos db después de inicializar la app para evitar la circularidad
    from app import db # Importa el objeto db
    db.init_app(app) 

    # 4. Registro de Blueprints (Módulos)
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    # 5. Rutas principales
    @app.route('/')
    def index():
        return render_template('index.html', title='Dashboard')

    return app
