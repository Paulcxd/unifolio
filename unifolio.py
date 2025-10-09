import os
from flask import Flask, render_template
from dotenv import load_dotenv

load_dotenv()

def create_app(config_object=None):
    # 1. Creación e inicialización de la aplicación Flask
    app = Flask(__name__, template_folder='app/templates')

    # 2. Configuración
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY') or 'super_secreto_dev',
        # Configuración de la DB
        SQLALCHEMY_DATABASE_URI=os.environ.get('DATABASE_URL'),
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )
    
    # 3. Inicialización de extensiones (DB, Migrate y Login)
    from app import db, migrate, login
    db.init_app(app)
    migrate.init_app(app, db)
    login.init_app(app)

    # 4. Registro de Blueprints (Módulos)
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    
    from app.accounts import bp as accounts_bp
    app.register_blueprint(accounts_bp, url_prefix='/accounts')
    
    from app.transactions import bp as transactions_bp
    app.register_blueprint(transactions_bp, url_prefix='/transactions')
    
    from app.reports import bp as reports_bp
    app.register_blueprint(reports_bp, url_prefix='/reports')

    # 5. Rutas principales
    @app.route('/')
    def index():
        return render_template('index.html', title='Dashboard')

    # 6. Context processor para hacer disponible datetime en las plantillas
    @app.context_processor
    def utility_processor():
        from datetime import datetime
        return dict(current_year=datetime.now().year)

    return app