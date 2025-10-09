from flask import render_template, request
from flask_login import login_required, current_user
from app.reports import bp
from app import db
from app.models import Account, CapitalTransaction
from sqlalchemy import func, extract
from datetime import datetime, timedelta
from decimal import Decimal


@bp.route('/')
@login_required
def index():
    """Dashboard de reportes financieros."""
    
    # Obtener parámetros de fecha
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=30)
    
    # Total de cuentas
    total_accounts = Account.query.filter_by(user_id=current_user.id).count()
    
    # Balance total
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    total_balance = sum(account.get_current_balance() for account in accounts)
    
    # Ingresos del período
    total_income = db.session.query(func.sum(CapitalTransaction.amount))\
        .filter(
            CapitalTransaction.user_id == current_user.id,
            CapitalTransaction.is_income == True,
            CapitalTransaction.date >= start_date
        ).scalar() or Decimal('0.00')
    
    # Egresos del período
    total_expenses = db.session.query(func.sum(CapitalTransaction.amount))\
        .filter(
            CapitalTransaction.user_id == current_user.id,
            CapitalTransaction.is_income == False,
            CapitalTransaction.date >= start_date
        ).scalar() or Decimal('0.00')
    
    # Transacciones por categoría (egresos)
    expenses_by_category = db.session.query(
        CapitalTransaction.category,
        func.sum(CapitalTransaction.amount).label('total')
    ).filter(
        CapitalTransaction.user_id == current_user.id,
        CapitalTransaction.is_income == False,
        CapitalTransaction.date >= start_date,
        CapitalTransaction.category.isnot(None)
    ).group_by(CapitalTransaction.category)\
     .order_by(func.sum(CapitalTransaction.amount).desc())\
     .limit(10).all()
    
    # Ingresos por categoría
    income_by_category = db.session.query(
        CapitalTransaction.category,
        func.sum(CapitalTransaction.amount).label('total')
    ).filter(
        CapitalTransaction.user_id == current_user.id,
        CapitalTransaction.is_income == True,
        CapitalTransaction.date >= start_date,
        CapitalTransaction.category.isnot(None)
    ).group_by(CapitalTransaction.category)\
     .order_by(func.sum(CapitalTransaction.amount).desc())\
     .limit(10).all()
    
    # Transacciones recientes
    recent_transactions = CapitalTransaction.query.filter_by(user_id=current_user.id)\
        .order_by(CapitalTransaction.date.desc())\
        .limit(10).all()
    
    return render_template('reports/index.html',
                         total_accounts=total_accounts,
                         total_balance=total_balance,
                         total_income=total_income,
                         total_expenses=total_expenses,
                         expenses_by_category=expenses_by_category,
                         income_by_category=income_by_category,
                         recent_transactions=recent_transactions,
                         start_date=start_date,
                         end_date=end_date)


@bp.route('/monthly')
@login_required
def monthly():
    """Reporte mensual detallado."""
    
    # Obtener año y mes de los parámetros
    year = request.args.get('year', datetime.utcnow().year, type=int)
    month = request.args.get('month', datetime.utcnow().month, type=int)
    
    # Ingresos del mes
    monthly_income = db.session.query(func.sum(CapitalTransaction.amount))\
        .filter(
            CapitalTransaction.user_id == current_user.id,
            CapitalTransaction.is_income == True,
            extract('year', CapitalTransaction.date) == year,
            extract('month', CapitalTransaction.date) == month
        ).scalar() or Decimal('0.00')
    
    # Egresos del mes
    monthly_expenses = db.session.query(func.sum(CapitalTransaction.amount))\
        .filter(
            CapitalTransaction.user_id == current_user.id,
            CapitalTransaction.is_income == False,
            extract('year', CapitalTransaction.date) == year,
            extract('month', CapitalTransaction.date) == month
        ).scalar() or Decimal('0.00')
    
    # Transacciones del mes
    transactions = CapitalTransaction.query.filter(
        CapitalTransaction.user_id == current_user.id,
        extract('year', CapitalTransaction.date) == year,
        extract('month', CapitalTransaction.date) == month
    ).order_by(CapitalTransaction.date.desc()).all()
    
    return render_template('reports/monthly.html',
                         year=year,
                         month=month,
                         monthly_income=monthly_income,
                         monthly_expenses=monthly_expenses,
                         transactions=transactions)