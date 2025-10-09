import os
import sys

# Agregamos la ruta raíz del proyecto al PATH para que Python encuentre 'unifolio' y 'app'
# Esto es crucial cuando se ejecuta fuera del entorno de Flask.
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Importamos la función de creación de la aplicación desde unifolio.py
# y los objetos de la DB
from unifolio import create_app
from app import db

# Importamos todos los modelos para que SQLAlchemy sepa qué tablas crear.
# Si no se importan, SQLAlchemy no las detecta.
from app.models import User, Account, CapitalTransaction 

# 1. Creamos la instancia de la aplicación
app = create_app()

# 2. Establecemos el contexto de la aplicación.
# Este bloque garantiza que Flask pueda acceder a la configuración de la DB (SQLALCHEMY_DATABASE_URI).
with app.app_context():
    print("Iniciando la creación de tablas en la base de datos...")
    
    # 3. Crea todas las tablas. SQLAlchemy ignora las que ya existen (idempotente).
    db.create_all() 
    
    print("Tablas 'users', 'accounts' y 'capital_transactions' creadas exitosamente.")

# NOTA: Este script finaliza con éxito (exit code 0), permitiendo que Gunicorn se inicie.
