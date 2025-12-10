from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from .models import Product, Account, Appointment

main_bp = Blueprint('main', __name__, url_prefix='')


@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    # quick metrics
    products = Product.query.count()
    accounts = Account.query.count()
    appointments = Appointment.query.count()
    return render_template('dashboard.html', products=products, accounts=accounts, appointments=appointments)
