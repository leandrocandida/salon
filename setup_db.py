"""Script simples para criar o banco e um usuário inicial."""
from salon import create_app
from salon.extensions import db
from salon.models import User


def create_database(admin_user=None, admin_email=None, admin_password=None):
    app = create_app()
    with app.app_context():
        db.create_all()
        if admin_user and admin_email and admin_password:
            if not User.query.filter_by(username=admin_user).first():
                u = User(username=admin_user, email=admin_email)
                u.set_password(admin_password)
                db.session.add(u)
                db.session.commit()
                print('Usuário admin criado:', admin_user)
            else:
                print('Usuário admin já existe')
        print('Banco criado/up-to-date.')


if __name__ == '__main__':
    # defaults for quick testing
    create_database(admin_user='admin', admin_email='admin@example.com', admin_password='secret123')
