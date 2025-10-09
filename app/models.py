from datetime import datetime
from app import db 
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from sqlalchemy import func 

# Mapeo Objeto-Relacional (ORM)

class User(UserMixin, db.Model):
    """Modelo para el usuario de la aplicación. Simplificado para uso personal."""
    __tablename__ = 'users' 

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True, nullable=False)
    email = db.Column(db.String(120), index=True, unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    totp_secret = db.Column(db.String(16)) # Para Two-Factor Auth (si se activa)
    role = db.Column(db.String(20), default='user')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relaciones: Un usuario puede tener múltiples cuentas y múltiples transacciones
    accounts = db.relationship('Account', backref='owner', lazy='dynamic', cascade='all, delete-orphan')
    transactions = db.relationship('CapitalTransaction', backref='registrant', lazy='dynamic', cascade='all, delete-orphan')

    # Métodos para manejo seguro de contraseñas
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Account(db.Model):
    """Modelo para rastrear diferentes cuentas financieras (e.g., Ahorros, Inversión)."""
    __tablename__ = 'accounts'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    initial_balance = db.Column(db.Numeric(10, 2), default=0.00)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación: Una cuenta tiene muchas transacciones
    capital_transactions = db.relationship('CapitalTransaction', backref='account', lazy='dynamic', cascade='all, delete-orphan')

    def get_current_balance(self):
        """Calcula el balance actual de la cuenta."""
        total = self.initial_balance
        for transaction in self.capital_transactions:
            if transaction.is_income:
                total += transaction.amount
            else:
                total -= transaction.amount
        return total

    def __repr__(self):
        return f'<Account {self.name}>'


class CapitalTransaction(db.Model):
    """Modelo para registrar ingresos y egresos de capital."""
    __tablename__ = 'capital_transactions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    account_id = db.Column(db.Integer, db.ForeignKey('accounts.id'), nullable=False)
    
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    is_income = db.Column(db.Boolean, nullable=False) # True para ingreso, False para egreso
    description = db.Column(db.String(255))
    category = db.Column(db.String(50))
    date = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    def __repr__(self):
        tipo = 'Ingreso' if self.is_income else 'Egreso'
        return f'<CapitalTransaction {tipo}: {self.amount}>'