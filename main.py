from flask import Flask

from services.football_api import init_cache
from routes.matches import matches_bp
from routes.competitions import competitions_bp
from routes.errors import register_error_handlers


def create_app():
    app = Flask(__name__)

    init_cache(app)

    app.register_blueprint(matches_bp)
    app.register_blueprint(competitions_bp)

    register_error_handlers(app)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
