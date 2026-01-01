from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_cors import CORS

db = SQLAlchemy()
bcrypt = Bcrypt()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['JWT_SECRET_KEY'] = 'super-secret-key'
    CORS(app)

    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # Import routes
    from routes.auth import auth_bp
    from routes.classes import class_bp
    from routes.bookings import booking_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(class_bp, url_prefix='/classes')
    app.register_blueprint(booking_bp, url_prefix='/booking')

    with app.app_context():
        db.create_all()  # Create tables if not exist

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
