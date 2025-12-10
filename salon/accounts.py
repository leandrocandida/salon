from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from .models import Account
from .forms import AccountForm
from .extensions import db

accounts_bp = Blueprint('accounts', __name__, url_prefix='/accounts')


@accounts_bp.route('/')
@login_required
def list_accounts():
    items = Account.query.order_by(Account.due_date).all()
    return render_template('accounts_list.html', items=items)


@accounts_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_account():
    form = AccountForm()
    if form.validate_on_submit():
        a = Account(kind=form.kind.data, description=form.description.data, amount=form.amount.data, due_date=form.due_date.data)
        db.session.add(a)
        db.session.commit()
        flash('Conta criada', 'success')
        return redirect(url_for('accounts.list_accounts'))
    return render_template('account_form.html', form=form)


@accounts_bp.route('/<int:id>/toggle_paid', methods=['POST'])
@login_required
def toggle_paid(id):
    a = Account.query.get_or_404(id)
    a.paid = not a.paid
    db.session.commit()
    flash('Status alterado', 'info')
    return redirect(url_for('accounts.list_accounts'))


@accounts_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_account(id):
    a = Account.query.get_or_404(id)
    db.session.delete(a)
    db.session.commit()
    flash('Conta excluída', 'info')
    return redirect(url_for('accounts.list_accounts'))
