from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from .models import Product, Account, Appointment, User, Client
from sqlalchemy import func
from datetime import datetime, timedelta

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
    clients = Client.query.count()
    return render_template('dashboard.html', products=products, accounts=accounts, appointments=appointments, clients=clients)


@main_bp.route('/reports/services-by-user')
@login_required
def services_by_user():
    """Relatório de serviços realizados por usuário"""
    # Obter todos os usuários
    users = User.query.all()
    
    # Criar lista de estatísticas por usuário
    user_stats = []
    for user in users:
        # Total de agendamentos
        total_appointments = Appointment.query.filter_by(user_id=user.id).count()
        
        # Agendamentos concluídos
        completed = Appointment.query.filter_by(user_id=user.id, status='completed').count()
        
        # Agendamentos agendados
        scheduled = Appointment.query.filter_by(user_id=user.id, status='scheduled').count()
        
        # Agendamentos cancelados
        cancelled = Appointment.query.filter_by(user_id=user.id, status='cancelled').count()
        
        # Valor total dos serviços realizados
        appointments_completed = Appointment.query.filter_by(user_id=user.id, status='completed').all()
        total_revenue = sum([a.service_obj.price if a.service_obj else 0 for a in appointments_completed])
        
        # Últimos agendamentos
        recent_appointments = Appointment.query.filter_by(user_id=user.id)\
            .order_by(Appointment.start_time.desc()).limit(5).all()
        
        user_stats.append({
            'user': user,
            'total': total_appointments,
            'completed': completed,
            'scheduled': scheduled,
            'cancelled': cancelled,
            'revenue': total_revenue,
            'recent': recent_appointments
        })
    
    return render_template('services_by_user.html', user_stats=user_stats)
