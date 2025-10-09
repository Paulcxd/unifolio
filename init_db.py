#!/usr/bin/env python3
"""
Script para inicializar la base de datos de Unifolio.
Crea todas las tablas definidas en los modelos.
"""

from unifolio import create_app
from app import db
from app.models import User, Account, CapitalTransaction

def init_database():
    """Inicializa la base de datos creando todas las tablas."""
    app = create_app()
    
    with app.app_context():
        print("🔧 Creando tablas en la base de datos...")
        
        # Crear todas las tablas
        db.create_all()
        
        print("✅ ¡Tablas creadas exitosamente!")
        print("\nTablas disponibles:")
        print("  - users")
        print("  - accounts")
        print("  - capital_transactions")
        
        # Verificar si ya existe algún usuario
        user_count = User.query.count()
        if user_count == 0:
            print("\n💡 Tip: Puedes crear tu primer usuario accediendo a /auth/register")
        else:
            print(f"\n✓ La base de datos ya contiene {user_count} usuario(s)")

if __name__ == '__main__':
    init_database()