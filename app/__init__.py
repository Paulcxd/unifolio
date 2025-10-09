from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate

# Inicialización de extensiones
db = SQLAlchemy()
login = LoginManager()
migrate = Migrate()
login.login_view = 'auth.login'
login.login_message = 'Por favor inicia sesión para acceder a esta página.'
login.login_message_category = 'warning'

# Función para cargar el usuario desde la sesión
@login.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))