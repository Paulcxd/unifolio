from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_moment import Moment # Para manejar fechas y horas

# Inicialización de extensiones
db = SQLAlchemy()
login = LoginManager()
moment = Moment()

# Configuramos la vista que maneja el login (Blueprint: 'auth', función: 'login')
login.login_view = 'auth.login'
# Mensaje que se muestra si un usuario no autenticado intenta acceder a una ruta protegida
login.login_message = 'Por favor, inicia sesión para acceder a esta página.'

# El resto del archivo puede quedar vacío por ahora.
# Si en el futuro tienes más extensiones, irán aquí.
