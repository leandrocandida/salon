#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para adicionar coluna is_admin na tabela User
e tornar o primeiro usuário (admin) um administrador
"""

from salon import create_app
from salon.extensions import db
from salon.models import User
from sqlalchemy import text

app = create_app()

with app.app_context():
    print("Adicionando coluna is_admin...")
    
    try:
        with db.engine.connect() as conn:
            # Adicionar coluna is_admin (padrão False)
            conn.execute(text('ALTER TABLE user ADD COLUMN is_admin BOOLEAN DEFAULT 0'))
            conn.commit()
        print('✓ Coluna is_admin adicionada')
    except Exception as e:
        print(f'is_admin: {e}')
    
    # Tornar o usuário 'admin' um administrador
    try:
        admin_user = User.query.filter_by(username='admin').first()
        if admin_user:
            admin_user.is_admin = True
            db.session.commit()
            print(f'✓ Usuário {admin_user.username} definido como administrador')
        else:
            print('⚠ Usuário admin não encontrado')
    except Exception as e:
        print(f'Erro ao atualizar usuário admin: {e}')
    
    print('\nMigração concluída!')
    print('Todos os novos usuários serão criados como não-admin por padrão.')
    print('Apenas administradores podem criar outros administradores.')
