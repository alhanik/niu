import logging
from flask import Flask

def build_flask_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return "Hello from Flask!"

    return app


def start_flask():
    app = build_flask_app()
    app.run(host="0.0.0.0", port=5000)