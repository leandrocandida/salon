from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from .models import Client
from .extensions import db
from datetime import datetime

clients_bp = Blueprint('clients', __name__, url_prefix='/clients')


@clients_bp.route('/')
@login_required
def list_clients():
    """Lista todos os clientes"""
    search = request.args.get('search', '')
    
    if search:
        clients = Client.query.filter(
            (Client.name.ilike(f'%{search}%')) | 
            (Client.phone.ilike(f'%{search}%')) |
            (Client.email.ilike(f'%{search}%'))
        ).order_by(Client.name).all()
    else:
        clients = Client.query.order_by(Client.name).all()
    
    return render_template('clients_list.html', clients=clients, search=search)


@clients_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_client():
    """Criar novo cliente"""
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        email = request.form.get('email')
        birth_date = request.form.get('birth_date')
        address = request.form.get('address')
        notes = request.form.get('notes')
        
        # Validações
        if not name:
            flash('Nome é obrigatório', 'danger')
            return render_template('client_form.html')
        
        # Converter data de nascimento
        birth_date_obj = None
        if birth_date:
            try:
                birth_date_obj = datetime.strptime(birth_date, '%Y-%m-%d').date()
            except ValueError:
                flash('Data de nascimento inválida', 'danger')
                return render_template('client_form.html')
        
        # Criar cliente
        client = Client(
            name=name,
            phone=phone,
            email=email,
            birth_date=birth_date_obj,
            address=address,
            notes=notes
        )
        
        db.session.add(client)
        db.session.commit()
        
        flash(f'Cliente {name} cadastrado com sucesso!', 'success')
        return redirect(url_for('clients.list_clients'))
    
    return render_template('client_form.html')


@clients_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_client(id):
    """Editar cliente existente"""
    client = Client.query.get_or_404(id)
    
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        email = request.form.get('email')
        birth_date = request.form.get('birth_date')
        address = request.form.get('address')
        notes = request.form.get('notes')
        
        # Validações
        if not name:
            flash('Nome é obrigatório', 'danger')
            return render_template('client_form.html', client=client)
        
        # Converter data de nascimento
        birth_date_obj = None
        if birth_date:
            try:
                birth_date_obj = datetime.strptime(birth_date, '%Y-%m-%d').date()
            except ValueError:
                flash('Data de nascimento inválida', 'danger')
                return render_template('client_form.html', client=client)
        
        # Atualizar dados
        client.name = name
        client.phone = phone
        client.email = email
        client.birth_date = birth_date_obj
        client.address = address
        client.notes = notes
        
        db.session.commit()
        flash(f'Cliente {name} atualizado com sucesso!', 'success')
        return redirect(url_for('clients.list_clients'))
    
    return render_template('client_form.html', client=client)


@clients_bp.route('/<int:id>/view')
@login_required
def view_client(id):
    """Ver detalhes do cliente"""
    client = Client.query.get_or_404(id)
    return render_template('client_view.html', client=client)


@clients_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_client(id):
    """Deletar cliente"""
    client = Client.query.get_or_404(id)
    
    # Verificar se há agendamentos vinculados
    if client.appointments:
        flash(f'Não é possível deletar {client.name} pois existem agendamentos vinculados', 'danger')
        return redirect(url_for('clients.list_clients'))
    
    name = client.name
    db.session.delete(client)
    db.session.commit()
    
    flash(f'Cliente {name} deletado com sucesso', 'info')
    return redirect(url_for('clients.list_clients'))
