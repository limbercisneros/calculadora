from flask import Flask
from models.db import db, login_manager   # ← usamos estos, no los recreamos
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev_secret_key')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data_sqlalchemy.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar extensiones correctamente
db.init_app(app)
login_manager.login_view = "auth.login"
login_manager.init_app(app)

# Import blueprints AFTER init_app
from routes.auth import auth_bp
from routes.calculator import calc_bp
from routes.history import history_bp
from models.user import User  # ensure model imported for create_all

app.register_blueprint(auth_bp)
app.register_blueprint(calc_bp)
app.register_blueprint(history_bp)

# Create tables if not exist (inside app context)
with app.app_context():
    db.create_all()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

if __name__ == "__main__":
    app.run(debug=True)
