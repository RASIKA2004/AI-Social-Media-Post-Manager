 
from flask import Flask, render_template
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

from config import Config
from database.db import db
from models.user import User
from routes.auth import auth_bp


# Create Flask application
app = Flask(__name__)

# Load configuration
app.config.from_object(Config)

# Enable CSRF protection
csrf = CSRFProtect(app)

# Initialize database
db.init_app(app)

# Configure login sessions
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"


# Load logged-in user from database
@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(User, int(user_id))
    except (ValueError, TypeError):
        return None


# Register authentication routes
app.register_blueprint(auth_bp)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Create database tables if needed
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        print("Database tables are ready!")

    app.run(debug=True)
 