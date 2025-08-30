from flask import Flask
from config.db import mongo
from controllers.user_controller import user_bp

def create_app():
    app = Flask(__name__)
    app.config["MONGO_URI"] = "mongodb://localhost:27017/mydatabase"

    mongo.init_app(app)

    # Register Blueprints (controllers)
    app.register_blueprint(user_bp, url_prefix="/users")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
