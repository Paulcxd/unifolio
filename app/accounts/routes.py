from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.accounts import bp
from app import db
from app.models import Account
from decimal import Decimal


@bp.route('/')
@login_required
def index():
    """Lista de cuentas del usuario."""
    accounts = Account.query.filter_by(user_id=current_user.id).order_by(Account.created_at.desc()).all()
    
    # Calcular balance total
    total_balance = sum(account.get_current_balance() for account in accounts)
    
    return render_template('accounts/index.html', accounts=accounts, total_balance=total_balance)


@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    """Crear nueva cuenta."""
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        initial_balance = request.form.get('initial_balance', '0')
        
        if not name:
            flash('El nombre de la cuenta es obligatorio', 'danger')
            return redirect(url_for('accounts.create'))
        
        try:
            initial_balance = Decimal(initial_balance)
        except:
            flash('Balance inicial inválido', 'danger')
            return redirect(url_for('accounts.create'))
        
        account = Account(
            user_id=current_user.id,
            name=name,
            description=description,
            initial_balance=initial_balance
        )
        
        try:
            db.session.add(account)
            db.session.commit()
            flash(f'Cuenta "{name}" creada exitosamente', 'success')
            return redirect(url_for('accounts.index'))
        except Exception as e:
            db.session.rollback()
            flash('Error al crear la cuenta', 'danger')
            return redirect(url_for('accounts.create'))
    
    return render_template('accounts/create.html')


@bp.route('/<int:account_id>')
@login_required
def detail(account_id):
    """Detalle de una cuenta específica."""
    account = Account.query.filter_by(id=account_id, user_id=current_user.id).first_or_404()
    
    # Obtener transacciones de la cuenta
    transactions = account.capital_transactions.order_by(account.capital_transactions.c.date.desc()).limit(20).all()
    
    return render_template('accounts/detail.html', account=account, transactions=transactions)


@bp.route('/<int:account_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(account_id):
    """Editar una cuenta."""
    account = Account.query.filter_by(id=account_id, user_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        
        if not name:
            flash('El nombre de la cuenta es obligatorio', 'danger')
            return redirect(url_for('accounts.edit', account_id=account_id))
        
        account.name = name
        account.description = description
        
        try:
            db.session.commit()
            flash('Cuenta actualizada exitosamente', 'success')
            return redirect(url_for('accounts.detail', account_id=account_id))
        except Exception as e:
            db.session.rollback()
            flash('Error al actualizar la cuenta', 'danger')
    
    return render_template('accounts/edit.html', account=account)


@bp.route('/<int:account_id>/delete', methods=['POST'])
@login_required
def delete(account_id):
    """Eliminar una cuenta."""
    account = Account.query.filter_by(id=account_id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(account)
        db.session.commit()
        flash(f'Cuenta "{account.name}" eliminada exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error al eliminar la cuenta', 'danger')
    
    return redirect(url_for('accounts.index'))