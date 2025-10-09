from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.transactions import bp
from app import db
from app.models import CapitalTransaction, Account
from datetime import datetime
from decimal import Decimal


@bp.route('/')
@login_required
def index():
    """Lista de transacciones del usuario."""
    page = request.args.get('page', 1, type=int)
    transactions = CapitalTransaction.query.filter_by(user_id=current_user.id)\
        .order_by(CapitalTransaction.date.desc())\
        .paginate(page=page, per_page=20, error_out=False)
    
    return render_template('transactions/index.html', transactions=transactions)


@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Crear nueva transacción."""
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    
    if not accounts:
        flash('Primero debes crear una cuenta', 'warning')
        return redirect(url_for('accounts.create'))
    
    if request.method == 'POST':
        account_id = request.form.get('account_id')
        amount = request.form.get('amount')
        is_income = request.form.get('is_income') == 'true'
        description = request.form.get('description')
        category = request.form.get('category')
        date_str = request.form.get('date')
        
        if not account_id or not amount:
            flash('Cuenta y monto son obligatorios', 'danger')
            return redirect(url_for('transactions.create'))
        
        # Verificar que la cuenta pertenece al usuario
        account = Account.query.filter_by(id=account_id, user_id=current_user.id).first()
        if not account:
            flash('Cuenta no válida', 'danger')
            return redirect(url_for('transactions.create'))
        
        try:
            amount = Decimal(amount)
            if amount <= 0:
                flash('El monto debe ser mayor a 0', 'danger')
                return redirect(url_for('transactions.create'))
        except:
            flash('Monto inválido', 'danger')
            return redirect(url_for('transactions.create'))
        
        # Parsear fecha
        try:
            date = datetime.strptime(date_str, '%Y-%m-%d') if date_str else datetime.utcnow()
        except:
            date = datetime.utcnow()
        
        transaction = CapitalTransaction(
            user_id=current_user.id,
            account_id=account_id,
            amount=amount,
            is_income=is_income,
            description=description,
            category=category,
            date=date
        )
        
        try:
            db.session.add(transaction)
            db.session.commit()
            tipo = 'Ingreso' if is_income else 'Egreso'
            flash(f'{tipo} registrado exitosamente', 'success')
            return redirect(url_for('transactions.index'))
        except Exception as e:
            db.session.rollback()
            flash('Error al crear la transacción', 'danger')
            return redirect(url_for('transactions.create'))
    
    return render_template('transactions/create.html', accounts=accounts)


@bp.route('/<int:transaction_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(transaction_id):
    """Editar una transacción."""
    transaction = CapitalTransaction.query.filter_by(id=transaction_id, user_id=current_user.id).first_or_404()
    accounts = Account.query.filter_by(user_id=current_user.id).all()
    
    if request.method == 'POST':
        account_id = request.form.get('account_id')
        amount = request.form.get('amount')
        is_income = request.form.get('is_income') == 'true'
        description = request.form.get('description')
        category = request.form.get('category')
        date_str = request.form.get('date')
        
        try:
            amount = Decimal(amount)
            if amount <= 0:
                flash('El monto debe ser mayor a 0', 'danger')
                return redirect(url_for('transactions.edit', transaction_id=transaction_id))
        except:
            flash('Monto inválido', 'danger')
            return redirect(url_for('transactions.edit', transaction_id=transaction_id))
        
        try:
            date = datetime.strptime(date_str, '%Y-%m-%d') if date_str else transaction.date
        except:
            date = transaction.date
        
        transaction.account_id = account_id
        transaction.amount = amount
        transaction.is_income = is_income
        transaction.description = description
        transaction.category = category
        transaction.date = date
        
        try:
            db.session.commit()
            flash('Transacción actualizada exitosamente', 'success')
            return redirect(url_for('transactions.index'))
        except Exception as e:
            db.session.rollback()
            flash('Error al actualizar la transacción', 'danger')
    
    return render_template('transactions/edit.html', transaction=transaction, accounts=accounts)


@bp.route('/<int:transaction_id>/delete', methods=['POST'])
@login_required
def delete(transaction_id):
    """Eliminar una transacción."""
    transaction = CapitalTransaction.query.filter_by(id=transaction_id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(transaction)
        db.session.commit()
        flash('Transacción eliminada exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error al eliminar la transacción', 'danger')
    
    return redirect(url_for('transactions.index'))