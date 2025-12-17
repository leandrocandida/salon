"""Script para atualizar o banco de dados com novas colunas."""
from salon import create_app
from salon.extensions import db

def migrate_database():
    app = create_app()
    with app.app_context():
        # Adicionar colunas usando SQL direto
        try:
            db.engine.execute('ALTER TABLE appointment ADD COLUMN user_id INTEGER')
            print('Coluna user_id adicionada')
        except Exception as e:
            print(f'Coluna user_id já existe ou erro: {e}')
        
        try:
            db.engine.execute('ALTER TABLE appointment ADD COLUMN status VARCHAR(20) DEFAULT "scheduled"')
            print('Coluna status adicionada')
        except Exception as e:
            print(f'Coluna status já existe ou erro: {e}')
        
        print('Migração concluída!')

if __name__ == '__main__':
    migrate_database()
