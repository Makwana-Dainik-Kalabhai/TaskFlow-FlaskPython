from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    # Import models here to ensure they're registered
    from app.models import User, Task
    
    # Create tables if they don't exist (for production)
    with app.app_context():
        db.create_all()
    
    # Register blueprints
    from app.routes import auth, main
    app.register_blueprint(auth)
    app.register_blueprint(main)
    
    return app