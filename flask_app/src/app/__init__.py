from flask import Flask
from app.config import Config
from app.infrastructure.models import db
from app.infrastructure.ml_client import FastAPIClient
from app.web.routes import web_bp

def create_app(config_class=Config):
    app = Flask(__name__, template_folder='web/templates')
    app.config.from_object(config_class)
    
    db.init_app(app)
    
    # Внедряем клиент ML API
    app.ml_client = FastAPIClient(base_url="http://127.0.0.1:8000")
    
    app.register_blueprint(web_bp)
    
    with app.app_context():
        db.create_all()
        
    return app