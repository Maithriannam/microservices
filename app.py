from flask import Flask

from config.config import Config
from database.db import db
from routes.payments import payments_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(payments_bp)

    @app.before_first_request
    def ensure_db():
        with app.app_context():
            db.create_all()

    return app


if __name__ == "__main__":
    app = create_app()
    port = int(app.config.get("PORT", 5001))
    app.run(host="0.0.0.0", port=port, debug=app.config.get("DEBUG", False))
