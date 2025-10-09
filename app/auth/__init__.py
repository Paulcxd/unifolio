# app/auth/__init__.py
from flask import Blueprint

# Creamos el Blueprint. Las rutas se registrarán en 'auth/routes.py'
bp = Blueprint('auth', __name__, template_folder='templates')

from app.auth import routes