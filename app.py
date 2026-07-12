from flask import Flask

# Create the Flask application
app = Flask(__name__)

# Home Route
@app.route("/")
def home():
    return "<h1>🚀 Welcome to AI Social Media Post Manager</h1><p>Your Flask application is running successfully!</p>"

# Run the application
if __name__ == "__main__":
    app.run(debug=True)