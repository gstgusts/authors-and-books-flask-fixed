from flask import Flask, render_template
from flask_cors import CORS
from flasgger import Swagger

from .models import Author, Book, Order
from .models.base import db


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    # ---- Swagger (Flasgger) ----
    # Swagger UI: /api/docs
    # Spec JSON:  /api/openapi.json
    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": "openapi",
                "route": "/api/openapi.json",
                # Only include /api routes in the spec
                "rule_filter": lambda rule: rule.rule.startswith("/api/"),
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/api/docs",
    }
    Swagger(app, config=swagger_config)

    # ---- CORS (API only) ----
    # Allows browsers to call /api/* endpoints from another origin
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # ---- DB ----
    db.init_app(app)
    with app.app_context():
        db.create_all()

    # ---- Web (templates) ----
    from .web.authors import authors_bp
    from .web.books import books_bp
    from .web.orders import orders_bp

    app.register_blueprint(authors_bp)  # /authors
    app.register_blueprint(books_bp)    # /books
    app.register_blueprint(orders_bp)   # /orders

    # ---- API ----
    from .api import api_bp
    app.register_blueprint(api_bp)      # /api/*

    @app.get("/")
    def home():
        return render_template(
            "home.html",
            author_count=Author.query.count(),
            book_count=Book.query.count(),
            order_count=Order.query.count(),
        )

    return app
