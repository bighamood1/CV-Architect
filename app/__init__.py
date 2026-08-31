import os

from flask import Flask, render_template
from dotenv import load_dotenv

from config import config_by_name
from .extensions import csrf, db, login_manager, migrate


def create_app(config_name=None):
    load_dotenv()
    app = Flask(__name__, instance_relative_config=True)
    selected_config = config_name or os.environ.get("FLASK_ENV", "development")
    app.config.from_object(config_by_name.get(selected_config, config_by_name["development"]))
    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    from .auth import auth_bp
    from .dashboard import dashboard_bp
    from .main import main_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)

    from .auth.forms import LogoutForm

    @app.context_processor
    def inject_shared_forms():
        return {"logout_form": LogoutForm()}

    register_error_handlers(app)
    return app


def register_error_handlers(app):
    @app.errorhandler(403)
    def forbidden(_error):
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(_error):
        db.session.rollback()
        return render_template("errors/500.html"), 500
