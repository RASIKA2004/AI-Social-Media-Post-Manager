from werkzeug.security import generate_password_hash

from database.db import db
from models.user import User


def register_user(name, email, password):
    """
    Validate registration details and create a new user.
    Returns (user, error_message).
    """

    name = name.strip()
    email = email.strip().lower()

    if not name or not email or not password:
        return None, "All fields are required."

    if len(name) > 100:
        return None, "Name must be 100 characters or fewer."

    if len(email) > 120:
        return None, "Email must be 120 characters or fewer."

    if User.query.filter_by(email=email).first():
        return None, "An account with this email already exists."

    user = User(
        name=name,
        email=email,
        password_hash=generate_password_hash(password)
    )

    try:
        db.session.add(user)
        db.session.commit()
        return user, None
    except Exception:
        db.session.rollback()
        raise