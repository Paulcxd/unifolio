# app/models.py

from werkzeug.security import generate_password_hash, check_password_hash
from unifolio import db # Importamos el objeto db desde unifolio.py

class User(db.Model):
    # Definición del nombre de la tabla
    __tablename__ = 'users' 

    # Columnas de la tabla (Basadas en tu esquema original)
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True, nullable=False)
    email = db.Column(db.String(120), index=True, unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    totp_secret = db.Column(db.String(16))
    role = db.Column(db.String(20), default='user')
    created_at = db.Column(db.DateTime, default=db.func.now())

    # Métodos para manejo seguro de contraseñas
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'