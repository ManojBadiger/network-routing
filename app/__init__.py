from flask import Flask
from .models import db
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from .routes.nodes import node_bp
    from .routes.edges import edge_bp
    from .routes.routes import route_bp

    app.register_blueprint(node_bp)
    app.register_blueprint(edge_bp)
    app.register_blueprint(route_bp)

    with app.app_context():
        db.create_all()

    return app
