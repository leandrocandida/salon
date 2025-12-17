from flask import Flask
from .config import Config
from .extensions import db, migrate, login_manager


def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(Config)

    # extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # blueprints
    from .auth import auth_bp
    from .main import main_bp
    from .inventory import inventory_bp
    from .accounts import accounts_bp
    from .appointments import appointments_bp
    from .services import services_bp
    from .users import users_bp
    from .clients import clients_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(accounts_bp)
    app.register_blueprint(appointments_bp)
    app.register_blueprint(services_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(clients_bp)

    return app
