# unifolio.py

import os
from flask import Flask, render_template

# Usaremos python-dotenv para cargar las variables de entorno desde el archivo .env
from dotenv import load_dotenv

# Cargar variables de entorno (como SECRET_KEY)
load_dotenv()

def create_app(config_object=None):
    # 1. Creación e inicialización de la aplicación Flask
    app = Flask(__name__)

    # 2. Configuración
    # Establecer la clave secreta desde la variable de entorno
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY') or 'super_secreto_dev'
    )
    
    # Podrías cargar más configuraciones aquí (DB_URL, etc.)

    # 3. Registro de Blueprints (Módulos)
    # Importar y registrar el módulo de autenticación
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    # 4. Rutas principales (Ej. Dashboard)
    @app.route('/')
    def index():
        # Por ahora, solo devuelve una página simple
        return render_template('index.html', title='Dashboard')

    return app

# Bloque de ejecución principal para desarrollo
if __name__ == '__main__':
    # Ejecutamos la función de creación de la aplicación
    app = create_app()
    # Ejecutamos Flask en modo depuración (no para producción en Pi)
    app.run(debug=True)