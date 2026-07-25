"""from flask import Flask, render_template

# Create the Flask application
app = Flask(__name__) #main application handle all requests and responses

# Home Route
@app.route("/") #when someone visits url , run the function home
def home():
      return render_template("index.html") #return this message when someone visits the home page
# Run the application
if __name__ == "__main__":
    app.run(debug=True) 
    #Automatically reload when you save changes.
    #Show detailed error messages if something goes wrong."""

from flask import Flask, render_template

from config import Config
from database.db import db

# Create Flask application
app = Flask(__name__)

# Load configuration
app.config.from_object(Config)

# Initialize SQLAlchemy
db.init_app(app)


# -------------------------------
# Routes
# -------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# Run Application
# -------------------------------

if __name__ == "__main__":

    with app.app_context(): #creates an application context, which is necessary for certain operations that require access to the current application instance.
        db.create_all()# checks if the database tables defined in your SQLAlchemy models exist, and if they don't, it creates them. This is useful for setting up the initial database schema.

    app.run(debug=True)