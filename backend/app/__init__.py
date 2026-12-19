from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from pathlib import Path

db = SQLAlchemy()

def create_app():
    frontend_dir = Path(__file__).resolve().parents[2] / "frontend"
    app = Flask(__name__, static_folder=str(frontend_dir), static_url_path="")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + str(Path(app.instance_path) / "smarthome.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    CORS(app)
    db.init_app(app)

    from . import models
    from .routes import api
    app.register_blueprint(api, url_prefix="/api")

    with app.app_context():
        db.create_all()
        from .services import initialize_defaults
        initialize_defaults()

    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    return app
