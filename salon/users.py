from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from .models import User
from .extensions import db
from werkzeug.security import generate_password_hash

users_bp = Blueprint('users', __name__, url_prefix='/users')


@users_bp.route('/')
@login_required
def list_users():
    """Lista todos os usuários do sistema"""
    # Apenas admin pode ver lista de todos os usuários
    if not current_user.is_admin:
        flash('Acesso negado. Apenas administradores podem gerenciar usuários.', 'danger')
        return redirect(url_for('main.index'))
    
    users = User.query.order_by(User.username).all()
    return render_template('users_list.html', users=users)


@users_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_user():
    """Criar novo usuário"""
    # Apenas admin pode criar novos usuários
    if not current_user.is_admin:
        flash('Acesso negado. Apenas administradores podem criar usuários.', 'danger')
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        password2 = request.form.get('password2')
        
        # Validações
        if not username or not email or not password:
            flash('Todos os campos são obrigatórios', 'danger')
            return render_template('user_form.html')
        
        if len(username) < 3:
            flash('Nome de usuário deve ter no mínimo 3 caracteres', 'danger')
            return render_template('user_form.html')
        
        if len(password) < 6:
            flash('Senha deve ter no mínimo 6 caracteres', 'danger')
            return render_template('user_form.html')
        
        if password != password2:
            flash('As senhas não conferem', 'danger')
            return render_template('user_form.html')
        
        # Verificar se usuário ou email já existe
        if User.query.filter((User.username == username) | (User.email == email)).first():
            flash('Usuário ou email já existe', 'warning')
            return render_template('user_form.html')
        
        # Criar usuário
        user = User(username=username, email=email)
        user.set_password(password)
        
        # Apenas admin pode definir outros admins
        if current_user.is_admin:
            user.is_admin = 'is_admin' in request.form
        
        db.session.add(user)
        db.session.commit()
        
        flash(f'Usuário {username} criado com sucesso!', 'success')
        return redirect(url_for('users.list_users'))
    
    return render_template('user_form.html')


@users_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_user(id):
    """Editar usuário existente"""
    user = User.query.get_or_404(id)
    
    # Usuários comuns só podem editar a si mesmos
    if not current_user.is_admin and current_user.id != id:
        flash('Acesso negado. Você só pode editar suas próprias informações.', 'danger')
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        password2 = request.form.get('password2')
        
        # Validações
        if not username or not email:
            flash('Nome de usuário e email são obrigatórios', 'danger')
            return render_template('user_form.html', user=user)
        
        if len(username) < 3:
            flash('Nome de usuário deve ter no mínimo 3 caracteres', 'danger')
            return render_template('user_form.html', user=user)
        
        # Verificar se usuário ou email já existe (exceto o próprio)
        existing = User.query.filter(
            ((User.username == username) | (User.email == email)) & (User.id != id)
        ).first()
        
        if existing:
            flash('Usuário ou email já existe', 'warning')
            return render_template('user_form.html', user=user)
        
        # Atualizar dados
        user.username = username
        user.email = email
        
        # Apenas admin pode alterar permissão de admin
        if current_user.is_admin:
            user.is_admin = 'is_admin' in request.form
        
        # Atualizar senha se fornecida
        if password:
            if len(password) < 6:
                flash('Senha deve ter no mínimo 6 caracteres', 'danger')
                return render_template('user_form.html', user=user)
            
            if password != password2:
                flash('As senhas não conferem', 'danger')
                return render_template('user_form.html', user=user)
            
            user.set_password(password)
        
        db.session.commit()
        flash(f'Usuário {username} atualizado com sucesso!', 'success')
        return redirect(url_for('users.list_users'))
    
    return render_template('user_form.html', user=user)


@users_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_user(id):
    """Deletar usuário"""
    # Apenas admin pode deletar usuários
    if not current_user.is_admin:
        flash('Acesso negado. Apenas administradores podem deletar usuários.', 'danger')
        return redirect(url_for('main.index'))
    
    user = User.query.get_or_404(id)
    
    # Não permitir deletar o próprio usuário
    if user.id == current_user.id:
        flash('Você não pode deletar seu próprio usuário', 'danger')
        return redirect(url_for('users.list_users'))
    
    username = user.username
    db.session.delete(user)
    db.session.commit()
    
    flash(f'Usuário {username} deletado com sucesso', 'info')
    return redirect(url_for('users.list_users'))


@users_bp.route('/<int:id>/toggle-active', methods=['POST'])
@login_required
def toggle_active(id):
    """Ativar/desativar usuário"""
    user = User.query.get_or_404(id)
    
    # Não permitir desativar o próprio usuário
    if user.id == current_user.id:
        flash('Você não pode desativar seu próprio usuário', 'danger')
        return redirect(url_for('users.list_users'))
    
    # Adicionar campo is_active se não existir
    if not hasattr(user, 'is_active'):
        flash('Funcionalidade de ativação não disponível', 'warning')
        return redirect(url_for('users.list_users'))
    
    user.is_active = not user.is_active
    db.session.commit()
    
    status = 'ativado' if user.is_active else 'desativado'
    flash(f'Usuário {user.username} {status} com sucesso', 'success')
    return redirect(url_for('users.list_users'))
